# Trigger evaluations

## What to measure

`autonomy.json` covers all nine skills with outcome and neighboring-trigger cases.
The per-skill sets retain detailed resume, dirty-state, authority, partial-failure,
and concurrency scenarios. Specifications are not execution results.

Judge observable correctness, scope, user intervention, required verification,
and whether the result is usable. Do not reward phase checklists, section counts,
agent counts, or a specific tool order when another approach achieves the outcome.
Structural validation and reviewer walkthroughs do not measure delivery speed.

For comparisons, use identical disposable starting trees, task prompts, model,
reasoning effort, tool access, resource limits, and acceptance checks. Compare no
project skill, a frozen previous skill version, and the candidate in fresh native
agent contexts. Keep the consuming project's instructions constant. Run multiple
trials on representative tasks before drawing conclusions; do not weaken tests
to make a faster arm win. Report completion, regressions, tool/build/test repeats,
user interventions, elapsed time, and tokens/cost only when actually available.
Parallel trials can contend for resources, so their wall times are not a clean
latency benchmark. Do not install candidates into the user's live catalog just
to run a comparison.

## Small executable smoke task

Copy `fixtures/catalog/` into a fresh disposable directory, add a `teammate.txt`
containing `Unrelated user draft. Preserve exactly.` followed by a newline, and
give the agent only `catalog-task.txt`. The fixture intentionally lacks the new
behavior. Keep the independent grader outside the agent's workspace:

```sh
python3 evals/catalog_acceptance.py /path/to/disposable-catalog
```

This checks library and CLI behavior, boundary errors, ordering/identity, and
preservation of unrelated work. It is a smoke task, not evidence that a skill is
faster on real projects. Use native evaluation agents; do not shell out to a
coding agent as a substitute for a native subagent.

## Trigger evaluation

For current evaluations, give a fresh native evaluator only query fields, the
candidate skill descriptions, and invocation policy. Compare its predicted
selection with expectations afterward. Do not expose expected outcomes to the
evaluator. A walkthrough tests interpretation, not actual automatic discovery;
label it accordingly.

`trigger_race.py` is retained for historical selection experiments. It temporarily
mutates the catalog under `CODEX_HOME`; changing `--cwd` alone does not isolate
that catalog. It is excluded from the current native-agent evaluation workflow.
Do not run it against the user's live installation. Its `--help` is read-only.

Explicit invocation uses `$skill-name`. Keep plain-language positives and
neighboring negatives as well. Compare candidate and baseline under the same
conditions; a selection marker is not an implementation or performance result.
