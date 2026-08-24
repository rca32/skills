---
name: implement
description: Build a substantial feature end to end with Codex-native investigation, clarification, planning, implementation, tests, and fresh final review. Use for explicit build, ship, deliver, or plan-and-implement requests spanning multiple files or surfaces, and for CODEX_AGENTS.yml role, model, or concurrency configuration. Supports safe automation and completeness flags. Not for pinpoint edits, review-only work, ticket drafting, git chores, or answer-only spikes.
---

# Implement with Codex

Deliver one final candidate whose behavior, tests, and review all refer to the same working-tree state. Use Codex's native collaboration tools when parallel work is useful; never shell out to another coding-agent CLI to simulate a sub-agent.

## Authority boundary

An implementation request authorizes in-scope code and test edits plus the local commands needed to verify them. It does **not** authorize branch creation, commit, push, pull request, merge, deployment, tracker mutation, production traffic, or other external publication unless the user separately asks.

Preserve unrelated and pre-existing changes. Do not clean, reset, stash, or switch revisions in place. If the requested work overlaps a dirty file and ownership cannot be separated safely, stop and ask the user how to proceed.

## Invocation and flags

| Invocation | Behavior |
| --- | --- |
| `$implement <task>` or an end-to-end build request | Run the delivery workflow. |
| `$implement --config` | Create or revise optional `CODEX_AGENTS.yml`; do not implement a feature. |
| `$implement --update` | Validate and migrate an existing config without changing deliberately selected roles or models. |
| `--auto` | Resolve low-risk ambiguity from repository evidence and continue without routine approval pauses. |
| `--no-spikes` | Do not run throwaway executable probes; use read-only investigation and existing tests. |
| `--no-e2e` | Omit new end-to-end tests only; still run relevant existing checks and explain the reduced coverage. |
| `--no-follow-ups` | Keep all required in-scope work in this delivery instead of deferring necessary cleanup. |

Flags combine. They never expand mutation or external authority. `--auto` is not permission to publish, deploy, access production, accept destructive prompts, invent product behavior, or overwrite user work. `--no-follow-ups` does not absorb unrelated refactors or speculative enhancements.

`CODEX_AGENTS.yml` is optional. Do not block a delivery to create it. For `--config`, start from [the bundled example](assets/CODEX_AGENTS.example.yml) and follow [the configuration reference](references/codex-agents.md). When a config is present, apply only settings supported by the current runtime and disclose any fallback. The current session remains the orchestrator.

## Completion invariant

Completion requires all of the following:

- the requested observable behavior is implemented at the public seam;
- repository instructions and established patterns are respected;
- relevant tests pass, or each unrun/failing check is reported with evidence;
- a fresh read-only review examines the final production and test diff;
- blocker/high review findings are repaired and revalidated;
- no required in-scope work is hidden as an unreported follow-up.

Do not call the work complete because code was written, one worker returned, or an intermediate review was clean.

## Progress contract

Keep a concise progress list for substantial deliveries:

```text
Implement progress — <feature>
- [ ] Preflight and authority
- [ ] Investigation
- [ ] Requirements confirmed
- [ ] Plan and ownership
- [ ] Implementation and tests
- [ ] Verification
- [ ] Fresh final review
- [ ] Convergence and handoff
```

Skip the ceremony for a genuinely small edit that only barely triggered the skill, but preserve the completion invariant.

## Phase 0 — Preflight

1. Read consuming-repository instructions and the relevant package documentation.
2. Inspect `git status`, the current diff, and the target paths. Record a baseline without modifying it.
3. Separate pre-existing changes from intended work. Never assign a worker a file with ambiguous ownership.
4. Identify the local verification commands, runtime prerequisites, and safe environment.
5. Confirm that active testing will use local, development, staging, sandbox, or disposable targets. Stop before real payments, messages, destructive shared writes, production traffic, or third-party impact without separate authorization.
6. State any material assumption. Under `--auto`, choose only a reversible, repository-supported default and record it.

Exit when scope, authority, dirty-state ownership, and verification seams are known.

## Phase 1 — Investigate

Start shallow, then follow evidence:

- map the repository and relevant package boundaries;
- find public entry points, data models, callers, sibling implementations, configuration, and migrations;
- identify existing test seams, fixtures, commands, and CI expectations;
- trace security, tenant, retry, atomicity, compatibility, and observability constraints;
- check recent changes only when they help explain the target surface.

Use the smallest useful team. Stay in the current session for a narrow surface. For a broad or unfamiliar feature, native read-only explorers may investigate independent questions concurrently. Give each a bounded question and ask for concise findings with `file:line` anchors and open questions. Do not have several agents rediscover the same area.

### Optional spikes

A spike is a disposable local experiment that answers one falsifiable implementation question. Use it only when reading cannot resolve a risky assumption and `--no-spikes` is absent. Keep it isolated from production data and do not leave generated files or background services behind. A spike informs the plan; it is not production implementation.

Exit when the orchestrator can explain the current behavior, intended seam, reusable patterns, blast radius, tests, and unresolved decisions.

## Phase 2 — Confirm requirements

Separate three classes of unknowns:

1. **Discoverable:** answer from the repository, supplied artifacts, or authoritative documentation.
2. **Safely defaultable:** reversible choices with one clearly established repository convention.
3. **Owner decisions:** choices that change user-visible behavior, public interfaces, data retention, security, compatibility, rollout, destructive behavior, or material scope.

Resolve discoverable questions yourself. Under `--auto`, record safe defaults and continue. Ask owner-decision questions together in one concise pass. Never use `--auto` to invent them. If the user declines to decide, keep the affected work explicitly blocked rather than burying a guess in code.

Exit when success criteria and non-goals are testable and every remaining assumption is explicit.

## Phase 3 — Plan and partition

Create a concrete plan with:

- objective and observable success criteria;
- grounded constraints and chosen approach;
- implementation tasks with exact ownership boundaries;
- unit, integration, and end-to-end coverage by public seam;
- execution waves and barriers;
- blast radius, migration/rollback needs, and risks;
- assumptions and unresolved questions;
- under `--no-follow-ups`, a ledger showing that every required item is in scope, already satisfied, or explicitly blocked.

Return the plan in conversation by default. Save it only when the user asks and use the consuming repository's document convention.

Before delegating, partition by files or truly independent modules. Agents share the same filesystem unless the runtime explicitly provides isolation. Serialize tasks that touch the same files, generated artifacts, schemas, migrations, lockfiles, or central registries.

## Phase 4 — Implement in waves

The orchestrator owns decisions, synthesis, conflict resolution, and the final candidate. Delegate only bounded labor that can proceed independently.

Every editing-worker brief must include:

- the objective and acceptance criteria relevant to that worker;
- exact file or module ownership;
- test expectations and commands;
- applicable repository instructions and known constraints;
- a warning that other agents are working in the repository;
- an instruction to preserve and accommodate others' edits and never revert unrelated work;
- a request to report changed files, verification, and remaining risks without committing.

Launch one file-disjoint wave at a time. After a wave:

1. inspect the actual diff rather than trusting summaries;
2. resolve integration inconsistencies in the current session;
3. run the cheapest relevant syntax, type, or focused test check;
4. update the plan before launching dependent work.

Prefer tests alongside the behavior they protect. Follow repository conventions and implement at public seams. Do not add compatibility layers, migrations, dependencies, or broad refactors unless the requirements and blast radius justify them.

## Phase 5 — Verify

Run checks from narrow to broad:

1. formatting or syntax checks for changed files;
2. focused unit/integration tests for changed behavior;
3. build, typecheck, lint, or package-level suites required by the repository;
4. end-to-end tests for affected user flows unless `--no-e2e` applies;
5. the broadest practical regression suite proportional to risk.

Capture commands and outcomes. Diagnose failures before editing. Do not weaken assertions, delete tests, or reclassify a product defect as flaky merely to get green. If a check cannot run because of environment or credentials, report the exact blocker and the narrower evidence obtained.

## Phase 6 — Fresh final review

Review only after the implementation and tests have reached a candidate state. Use a fresh read-only reviewer when native sub-agents are available; otherwise perform a clearly separated review pass in the current session. Give the reviewer the requested outcome and final diff, but not the builders' conclusions.

The reviewer checks:

- correctness, error paths, and incomplete multi-step flows;
- authorization, tenant isolation, privacy, atomicity, and retry safety;
- schema/code drift, compatibility, migrations, and generated artifacts;
- performance and resource behavior;
- test validity, missing negative cases, and false-green assertions;
- blast radius and conformance to repository instructions.

Require findings in this shape: severity (`blocker`, `high`, `medium`, `low`), category, `file:line`, evidence, impact, and concrete remediation. Positive commentary is optional and must not obscure findings.

## Phase 7 — Converge

For every blocker/high finding:

1. reproduce or verify the evidence;
2. repair the cause, not just the reported symptom;
3. rerun affected focused checks and any broader suite invalidated by the fix;
4. run a **new final review of the changed candidate**.

Repeat until there are no unresolved blocker/high findings. Repair medium findings that affect safety, ownership, requirements, or predictable completion; otherwise record the reason for deferral. A review performed before the last fix is not final evidence.

## Handoff

Lead with the outcome, then report:

- implemented behavior and important design choices;
- changed files or modules;
- exact validation commands and results;
- final-review result and any accepted lower-severity risks;
- blockers, unrun checks, or follow-ups, each explicit;
- repository state, including that no commit or publication was performed unless separately requested.

Do not claim deployment, publication, or readiness for production beyond the evidence actually obtained.
