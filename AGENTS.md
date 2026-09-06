# Repository contract for Codex skills

When the `rtk` command is available, prefix shell commands with it to keep command output compact.

## Mission

Build outcome-focused skills that let the model choose an effective approach.
`skills/` is the authoring source. Research documents and untracked imports are
input only, never installed output.

## Package contract

Every installable skill lives at `skills/<name>/` and contains:

- `SKILL.md` with supported `name` and concise, discriminating `description` frontmatter;
- `agents/openai.yaml` with quoted UI strings and a `$skill-name` default prompt;
- only the `references/`, `scripts/`, or `assets/` that `SKILL.md` actually uses.

Keep cross-skill trigger and execution cases under root `evals/`. Do not add
per-skill README files. Catalog and installation guidance belong in root
`README.md`.

## Runtime boundaries

- Inspection, review, analysis, roleplay, and drafting are conversation outputs
  unless the user explicitly asks to save them.
- A build or fix request authorizes the necessary in-scope code and test edits,
  but not commit, branch creation, push, pull request, merge, deployment, tracker
  mutation, or publication unless separately requested.
- Preserve dirty worktrees and unrelated changes. Do not clean, reset, stash,
  switch revisions in place, or include unrelated paths in a task.
- Use local, development, staging, sandbox, or disposable targets for active
  tests. Real payments, messages, destructive writes, production traffic, and
  third-party systems require separate explicit authorization and reconciliation.
- Repository instructions in a consuming project override bundled paths,
  commands, and document conventions.

## Codex-native orchestration

Use Codex's native collaboration tools when an invoked skill calls for parallel
work. Prefer the smallest useful fleet, bounded tasks, and disjoint file
ownership. Agents share a filesystem unless the runtime explicitly provides
isolation, so serialize overlapping writes. Never shell out to another coding
agent merely to simulate a native subagent.

The orchestrator owns synthesis, decisions, plan approval, conflict resolution,
and completion. Workers must be told that they are not alone in the codebase,
must preserve others' edits, and own only their assigned files. Fresh read-only
reviewers must not inherit builder conclusions when isolation is available.

## Authoring workflow

When `writing-great-skills` is available, use it for trigger design, information
hierarchy, pressure testing, and pruning. Otherwise apply the fallback directly:
define the positive and neighboring-negative triggers, mutation authority,
observable completion, branches, and non-ownership before drafting, then test
those boundaries with realistic prompts. Use the installed `skill-creator` for
initialization, `agents/openai.yaml`, and structural validation. Keep a skill
self-contained; when optional companion skills are absent, state a complete
fallback.

Prefer concise entrypoints and progressive disclosure. Put fragile repeated
mechanics in tested scripts, branch-specific detail in directly linked
references, and copied output material in assets.

Give the model goals, essential boundaries, and observable completion criteria.
Do not prescribe phase sequences, question counts, document lengths, or review
fleets without a concrete task-specific reason. Reuse established decisions and
evidence. Evaluate resulting behavior and cost, not conformity to a preferred
procedure; concise instructions alone do not prove better performance.

## Required validation

For every changed skill:

1. Run the installed `quick_validate.py`.
2. Execute or syntax-check changed scripts against disposable inputs.
3. Check for TODO scaffolding, local absolute paths, stale Claude-only tool names,
   unsupported frontmatter, and broken relative references.
4. Forward-test realistic positive and neighboring negative prompts; include
   ambiguous authorization, dirty state, partial failure, and concurrent writers
   when relevant.
5. Run separate Standards and requested-outcome reviews. When isolated reviewers
   are unavailable, keep the two passes separate and disclose the fallback.
6. Stage the intended source changes and run `git diff --check`.

Do not publish with unresolved blocker or high findings.

## Distribution

Only when the user explicitly authorizes publication and installation, confirm
the branch contains only intended changes, validate, commit, and push the source
branch before installing from it. Installation is not evidence that unpublished
local source is correct. After installation, compare installed files against the
published branch and start a new Codex session to refresh discovery.
