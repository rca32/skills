# Durable progress

Use one small record to make resumption cheaper. Follow the consuming repository's convention, otherwise reuse the existing task `INDEX.md` or create `docs/tasks/<feature-slug>/INDEX.md` for an authorized direct implementation. No PRD, companion skill, or separate task files are prerequisites.

## Permission and ownership

Use existing user or repository authority to maintain progress. Once granted for a delivery, it covers resumed turns and normal checkpoints; initial document creation alone does not grant ongoing updates. If authority is absent, offer once and continue implementation with conversational progress while unanswered. Honor later revocation and read-only requests.

The orchestrator is the sole progress writer during delegated work. Re-read the record before an update; preserve independent edits and resolve ambiguous overlaps before writing. Verify the update afterward. Repair partial state safely or report it as unsynchronized, without stopping independent implementation or creating a duplicate tracker.

## Keep only what helps the next session

Record completed outcomes, remaining work/blockers, last useful verification, and next action. Update at meaningful changes in state and before handoff, not after every command. Preserve acceptance criteria and useful task links. Keep mutable progress out of PRDs and individual task specifications.

Use `Pending`, `In Progress`, `Blocked`, and `Done`, or the repository's equivalents. Done requires the item's acceptance criteria and required checks/review to be satisfied, not merely code or a commit. Keep summary counts consistent and reopen items whose completion evidence becomes invalid.

Verification needs the command/result and enough code/environment context to assess whether it still applies. Use an existing revision, diff, log, or artifact reference; add a content digest only when it resolves ambiguity about changed inputs. Do not invent a fingerprint system, copy full logs, or record secrets. If evidence cannot be tied to current inputs, recheck the affected target.

For a long or concurrent delivery, also retain the original review base/intended scope, known related running work, applicable resource limits, and the latest useful failure hypothesis. Revalidate running jobs on resume. A compact `Delivery checkpoint` section in the existing index is sufficient; do not impose new columns on an existing record.

A new index can be as small as a task table with outcome/acceptance, status, evidence/blocker, and a next-action paragraph. Select a task-specific destination and never overwrite an unrelated index.

## Commits and resumption

Record successful authorized batch hashes when useful. Do not recursively commit just to record each new hash. Distinguish verified uncommitted work from unfinished work; neither a clean tree nor a commit proves delivery completion.

On resume, compare the checkpoint with the actual diff, related history, running jobs, and still-valid checks. Reuse what remains true, state the shortest remaining path, and continue. Checkpointing is not crash-proof: an unexpected termination may precede the latest update.
