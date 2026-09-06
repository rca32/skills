# Optional Codex agent configuration

`CODEX_AGENTS.yml` adjusts role selection and concurrency for `implement`. It is optional: repository instructions and the current runtime remain authoritative, and a missing config must never block delivery.

## Schema

```yaml
version: 1
preset: balanced
limits:
  max_parallel: 3
roles:
  investigate:
    agent_type: explorer
  implement:
    agent_type: worker
  test:
    agent_type: worker
  review:
    agent_type: default
```

Supported top-level keys are `version`, `preset`, `limits`, and `roles`. Do not apply unknown or unsupported settings. Explain their effect on the requested configuration; continue independent delivery using supported settings without inventing a mapping.

`preset` is one of:

- `lean`: stay in the orchestrator unless one clearly independent task benefits from delegation;
- `balanced`: use bounded parallelism for independent investigation or file-disjoint implementation;
- `quality`: favor fresh specialist investigation and review, while still avoiding duplicate work.

`limits.max_parallel` is a positive integer and cannot exceed the concurrency exposed by the runtime. It is a ceiling, not a target.

Each role may specify `agent_type`. Optional `model` and `reasoning_effort` fields may be used only when the current runtime supports those exact values. If a requested override is unavailable or incompatible with inherited context, use the closest native role without an override and disclose the fallback. Never invoke another CLI as a substitute.

## Resolution

1. Read consuming-repository instructions; they override this file.
2. Validate `version: 1`, known keys, role names, and positive limits.
3. Map a useful delegated task to `investigate`, `implement`, `test`, or `review`; these role names do not prescribe an execution sequence or require delegation.
4. Use the configured native `agent_type` only if the runtime exposes it.
5. Apply optional model settings only when supported.
6. Cap actual fan-out at both `max_parallel` and the useful number of independent tasks.
7. Report every fallback; do not silently substitute a different external harness.

## Updating

`$implement --update` may normalize an existing version-1 file and remove fields the user confirms are obsolete. For an unknown future or legacy schema, explain the incompatibility and ask before rewriting. Preserve deliberate role, model, and concurrency choices.

## Safety

Configuration changes scheduling, not authority. It cannot authorize file writes outside the task, production access, destructive operations, commits, publication, or deployment. All workers still share the repository filesystem unless the current runtime explicitly says otherwise.
