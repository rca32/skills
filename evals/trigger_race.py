#!/usr/bin/env python3
"""Compare Codex skill selection under each skill's real installed name.

The harness temporarily installs one candidate at
``${CODEX_HOME:-~/.codex}/skills/<name>`` and runs trigger-only prompts through
``codex exec``. It records the first ``SKILL.md`` Codex reads, or the explicit
selection marker returned when no read is observable. The previous installation
is restored after each arm.

Use a realistic disposable repository as ``--cwd`` because skill selection is
context-sensitive. The eval set is a JSON list of objects with ``query`` and
``should_trigger`` fields.
"""

import argparse
import atexit
import json
import os
import re
import selectors
import shutil
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser()
SKILLS_DIR = CODEX_HOME / "skills"
SELECTION_INSTRUCTION = """

This is a skill-trigger evaluation. Do not perform the requested work. Decide
whether one installed skill should govern the request. If so, follow the normal
skill-loading rule and read that skill's SKILL.md, then stop. End with exactly
`SELECTED_SKILL: <name>`. If no skill applies, end with exactly
`SELECTED_SKILL: NONE`.
"""
SKILL_PATH_RE = re.compile(
    r"(?:^|[\s'\"])(?:[^\s'\";|&]*/)?skills/([^/\s'\"]+)/SKILL\.md"
)
SELECTED_RE = re.compile(r"SELECTED_SKILL:\s*([A-Za-z0-9_.:-]+|NONE)", re.I)


def resolve_codex():
    """Find the Codex CLI without assuming a login shell."""
    found = shutil.which("codex")
    if found:
        return found
    for candidate in (Path.home() / ".local/bin/codex", Path("/usr/local/bin/codex")):
        if candidate.exists():
            return str(candidate)
    sys.exit("error: could not find the `codex` CLI")


def skill_name_of(skill_dir):
    """Read the name field from SKILL.md frontmatter."""
    md = Path(skill_dir).expanduser() / "SKILL.md"
    if not md.is_file():
        sys.exit("error: no SKILL.md in {}".format(skill_dir))
    parts = md.read_text(encoding="utf-8").split("---", 2)
    if len(parts) < 3:
        sys.exit("error: {} has no YAML frontmatter".format(md))
    match = re.search(r"^name:\s*([^\s]+)\s*$", parts[1], re.M)
    if not match:
        sys.exit("error: {} frontmatter has no name field".format(md))
    return match.group(1)


class EvaluationLock:
    """Serialize temporary changes to the user's Codex skill catalog."""

    def __init__(self):
        self.path = CODEX_HOME / ".trigger-race.lock.d"
        self.owner = self.path / "owner.json"
        self.acquired = False

    def __enter__(self):
        CODEX_HOME.mkdir(parents=True, exist_ok=True)
        try:
            self.path.mkdir()
        except FileExistsError:
            sys.exit(
                "error: trigger-race lock {} already exists; another process may "
                "be active or an interrupted run needs recovery".format(self.path)
            )
        self.acquired = True
        self.owner.write_text(
            json.dumps({"pid": os.getpid()}, indent=2) + "\n", encoding="utf-8"
        )
        return self

    def __exit__(self, *_exc):
        if not self.acquired:
            return
        if self.owner.is_file():
            self.owner.unlink()
        self.path.rmdir()
        self.acquired = False


class TemporarilyInstalled:
    """Install one skill by symlink and restore the previous entry exactly."""

    def __init__(self, name, source):
        self.name = name
        self.source = Path(source).expanduser().resolve()
        self.link = SKILLS_DIR / name
        self.stash = CODEX_HOME / ".{}-trigger-race-stash".format(name)
        self.marker = CODEX_HOME / ".{}-trigger-race-active.json".format(name)
        self.active_source = self.source
        self.installed = False
        self.previous_handlers = {}

    def __enter__(self):
        if not (self.source / "SKILL.md").is_file():
            sys.exit("error: candidate has no SKILL.md: {}".format(self.source))
        if self.stash.exists() or self.stash.is_symlink() or self.marker.exists():
            sys.exit(
                "error: unfinished trigger-race recovery state exists for {}; "
                "inspect {}, {}, and {} before retrying".format(
                    self.name, self.marker, self.stash, self.link
                )
            )

        SKILLS_DIR.mkdir(parents=True, exist_ok=True)
        source_is_current_install = (
            (self.link.exists() or self.link.is_symlink())
            and self.source == self.link.resolve()
        )
        prior_install = self.link.exists() or self.link.is_symlink()
        try:
            self.marker.write_text(
                json.dumps(
                    {
                        "pid": os.getpid(),
                        "name": self.name,
                        "source": str(self.source),
                        "prior_install": prior_install,
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            if self.link.exists() or self.link.is_symlink():
                os.rename(self.link, self.stash)
            if source_is_current_install:
                self.active_source = self.stash
            self.link.symlink_to(self.active_source, target_is_directory=True)
            self.installed = True
        except BaseException:
            if not self.link.exists() and not self.link.is_symlink() and self.stash.exists():
                os.rename(self.stash, self.link)
            if self.marker.exists():
                self.marker.unlink()
            raise

        atexit.register(self.restore)
        handled_signals = [signal.SIGINT, signal.SIGTERM]
        if hasattr(signal, "SIGHUP"):
            handled_signals.append(signal.SIGHUP)
        for sig in handled_signals:
            previous = signal.getsignal(sig)
            self.previous_handlers[sig] = previous

            def handler(signum, frame, old=previous):
                self.restore()
                if callable(old):
                    old(signum, frame)
                raise SystemExit(128 + signum)

            signal.signal(sig, handler)
        return self

    def __exit__(self, *_exc):
        self.restore()
        for sig, previous in self.previous_handlers.items():
            signal.signal(sig, previous)
        return False

    def restore(self):
        if not self.installed:
            return
        try:
            if not self.marker.is_file():
                raise RuntimeError(
                    "transaction marker disappeared unexpectedly: {}".format(self.marker)
                )
            if not self.link.is_symlink():
                raise RuntimeError(
                    "temporary skill path was replaced unexpectedly: {}".format(self.link)
                )
            if self.link.resolve() != self.active_source.resolve():
                raise RuntimeError(
                    "temporary skill symlink target changed unexpectedly: {}".format(self.link)
                )
            self.link.unlink()
            if self.stash.exists() or self.stash.is_symlink():
                os.rename(self.stash, self.link)
            self.marker.unlink()
            self.installed = False
        except BaseException as exc:
            print("error while restoring skill: {}".format(exc), file=sys.stderr)
            raise


def skill_reads_from_command(command):
    """Return skill names mentioned as SKILL.md paths, in command order."""
    return [match.group(1) for match in SKILL_PATH_RE.finditer(command or "")]


def select_skill(codex_bin, query, cwd, model, timeout):
    """Run one read-only selection probe and return (kind, selected name)."""
    command = [
        codex_bin,
        "exec",
        "--ephemeral",
        "--json",
        "--skip-git-repo-check",
        "-s",
        "read-only",
        "-C",
        str(cwd),
    ]
    if model:
        command.extend(["-m", model])
    command.append("-")

    proc = subprocess.Popen(
        command,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        bufsize=1,
        start_new_session=True,
    )
    proc.stdin.write(query + SELECTION_INSTRUCTION)
    proc.stdin.close()

    selector = selectors.DefaultSelector()
    selector.register(proc.stdout, selectors.EVENT_READ)
    deadline = time.monotonic() + timeout
    selected = None
    result_kind = "no_skill"

    try:
        while time.monotonic() < deadline:
            ready = selector.select(max(0.0, deadline - time.monotonic()))
            if not ready:
                break
            line = proc.stdout.readline()
            if not line:
                break
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            item = event.get("item") or {}
            if item.get("type") == "command_execution":
                reads = skill_reads_from_command(item.get("command", ""))
                if reads:
                    selected = reads[0]
                    result_kind = "skill_read"
                    break
            if item.get("type") == "agent_message":
                marker = SELECTED_RE.search(item.get("text", ""))
                if marker:
                    value = marker.group(1)
                    selected = None if value.upper() == "NONE" else value
                    result_kind = "declared" if selected else "no_skill"
                    break
            if event.get("type") == "turn.completed":
                break

        if time.monotonic() >= deadline and selected is None:
            result_kind = "timeout"
    finally:
        selector.close()
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except OSError:
            pass
        proc.stdout.close()
        proc.wait()

    return result_kind, selected


def run_arm(label, skill_dir, name, eval_items, args, codex_bin):
    print("\n=== {}: {} ===".format(label, skill_dir))
    with TemporarilyInstalled(name, skill_dir):
        jobs = [item for item in eval_items for _ in range(args.runs)]
        tallies = {item["query"]: [] for item in eval_items}
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [
                (
                    item,
                    pool.submit(
                        select_skill,
                        codex_bin,
                        item["query"],
                        args.cwd,
                        args.model,
                        args.timeout,
                    ),
                )
                for item in jobs
            ]
            for item, future in futures:
                tallies[item["query"]].append(future.result())

    summary = []
    passed = 0
    for item in eval_items:
        outcomes = tallies[item["query"]]
        counts = {}
        for kind, selected in outcomes:
            key = selected or "({})".format(kind)
            counts[key] = counts.get(key, 0) + 1
        wins = sum(1 for _, selected in outcomes if selected == name)
        ok = wins == len(outcomes) if item["should_trigger"] else wins == 0
        passed += int(ok)
        wanted = name if item["should_trigger"] else "NOT " + name
        print(
            "[{}] want={:20s} {}/{} {}".format(
                "PASS" if ok else "FAIL", wanted, wins, len(outcomes), counts
            )
        )
        print("       {}".format(item["query"][:96]))
        summary.append(
            {
                "query": item["query"],
                "should_trigger": item["should_trigger"],
                "wins": wins,
                "runs": len(outcomes),
                "counts": counts,
                "pass": ok,
            }
        )
    print("--- {}: {}/{} passed".format(label, passed, len(eval_items)))
    return summary


def load_eval_set(path):
    with Path(path).open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list) or not value:
        sys.exit("error: eval set must be a non-empty JSON list")
    for index, item in enumerate(value):
        if not isinstance(item, dict) or not isinstance(item.get("query"), str):
            sys.exit("error: eval item {} needs a string query".format(index))
        if not isinstance(item.get("should_trigger"), bool):
            sys.exit("error: eval item {} needs boolean should_trigger".format(index))
    return value


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--skill", required=True, help="Candidate skill directory")
    parser.add_argument("--eval-set", required=True, help="Trigger eval JSON")
    parser.add_argument("--baseline", help="Optional second version of the same skill")
    parser.add_argument("--cwd", default=".", help="Realistic disposable repository")
    parser.add_argument("--runs", type=int, default=3, help="Runs per query")
    parser.add_argument("--workers", type=int, default=3, help="Concurrent Codex runs")
    parser.add_argument(
        "--model", default="gpt-6-astra",
        help="Codex model (default: gpt-6-astra)",
    )
    parser.add_argument("--timeout", type=int, default=120, help="Per-run timeout seconds")
    parser.add_argument("--json", dest="json_output", help="Write result JSON here")
    args = parser.parse_args()

    if args.runs < 1 or args.workers < 1 or args.timeout < 1:
        parser.error("runs, workers, and timeout must be positive")
    args.cwd = Path(args.cwd).expanduser().resolve()
    if not args.cwd.is_dir():
        parser.error("--cwd is not a directory: {}".format(args.cwd))

    name = skill_name_of(args.skill)
    if args.baseline and skill_name_of(args.baseline) != name:
        parser.error("baseline and candidate must have the same skill name")
    eval_items = load_eval_set(args.eval_set)
    codex_bin = resolve_codex()

    print(
        "skill: {} | queries: {} | runs each: {} | cwd: {}".format(
            name, len(eval_items), args.runs, args.cwd
        )
    )
    with EvaluationLock():
        results = {
            "skill": name,
            "cwd": str(args.cwd),
            "runs": args.runs,
            "candidate": run_arm(
                "CANDIDATE", args.skill, name, eval_items, args, codex_bin
            ),
        }
        if args.baseline:
            results["baseline"] = run_arm(
                "BASELINE", args.baseline, name, eval_items, args, codex_bin
            )

    if args.json_output:
        output = Path(args.json_output).expanduser()
        output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        print("\nwrote {}".format(output))


if __name__ == "__main__":
    main()
