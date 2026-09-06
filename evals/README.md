# Trigger evaluations

Trigger eval sets pair realistic requests with whether a skill should govern the turn. Near-miss negatives are especially useful because they expose descriptions that overlap adjacent skills.

```json
[
  {"query": "build this feature end to end", "should_trigger": true},
  {"query": "review this diff without editing", "should_trigger": false}
]
```

## Run a candidate

Use a realistic disposable repository for `--cwd`; selection depends on repository context.

The harness defaults to GPT-6 Astra (`gpt-6-astra`) and passes the model explicitly
to Codex, including when `--cwd` points outside this repository. Use `--model` to
select another model for both candidate and baseline runs.

```sh
python3 evals/trigger_race.py \
  --skill skills/implement \
  --eval-set evals/implement/trigger_eval.json \
  --cwd /path/to/disposable-app \
  --runs 3
```

Compare it with another version of the same skill:

```sh
python3 evals/trigger_race.py \
  --skill skills/implement \
  --baseline ~/.codex/skills/implement \
  --eval-set evals/implement/trigger_eval.json \
  --cwd /path/to/disposable-app \
  --runs 5
```

The harness serializes catalog mutation with an atomic `.trigger-race.lock.d` directory, temporarily symlinks the candidate under its real name in `${CODEX_HOME:-~/.codex}/skills`, and restores the previous entry after each arm. It runs `codex exec` in a read-only sandbox with a trigger-only instruction, then records the first skill `SKILL.md` read or Codex's explicit `SELECTED_SKILL` marker.

Do not run this concurrently with manual skill installation. Each transaction writes a `.NAME-trigger-race-active.json` marker before touching the installed entry. If a process was forcibly killed, inspect that marker, the matching `.NAME-trigger-race-stash`, the installed symlink, and the lock directory before restoring them manually. The harness fails closed instead of overwriting recovery state.

Explicit invocation in Codex uses `$skill-name`, not the slash-command syntax used by the source Alamops fixtures. Plain-language positives are still necessary to test implicit discovery. Absolute scores vary by model and repository; compare candidate and baseline under the same conditions.
