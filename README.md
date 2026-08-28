# Alamops skills for Codex

This experimental branch ports the Alamops skill collection to Codex. It keeps
the original outcome-oriented workflows while replacing Claude-specific agent
calls and global configuration with Codex skills, native subagents, repository
permissions, and `agents/openai.yaml` metadata.

## Skills

| Skill | Use it for |
| --- | --- |
| `appstore-review` | Read-only App Store guideline readiness audits using the current Apple rules. |
| `appstore-seo` | App Store and Google Play metadata, keyword, creative, and Apple Ads planning. |
| `break-fix` | Authorized adversarial testing of a running local/dev/staging app, with an optional fix loop. |
| `bro` | Explicitly requested plain-language restatement of the previous response. |
| `business-review` | Buyer personas, ICP selection, positioning, pricing, and product-experience critique. |
| `code-review` | Read-only review of a PR, branch, commit range, or working-tree change. |
| `complexity-optimizer` | Codebase complexity analysis and safe, behavior-preserving performance optimization. |
| `create-tasks` | Deep repository-grounded engineering and QA task sets. |
| `first-principles` | Explicit first-principles reframing of consequential product, engineering, or process decisions. |
| `implement` | Codex-native investigate, clarify, plan, parallel build, test, review, and fix orchestration. |
| `rpg-persona` | Skeptical buyer roleplay with coaching after each turn. |
| `to-prd` | Forward or reverse-engineered product requirements documents. |

## What changed from Alamops

- Each package includes Codex `agents/openai.yaml` metadata.
- Frontmatter descriptions are compact enough for the Codex skill catalog.
- `implement` uses native Codex subagents and optional `CODEX_AGENTS.yml`; it does
  not shell out to Claude, Cursor, Gemini, Kimi, Grok, or another Codex CLI.
- Analysis and draft skills write repository files only when the user asks to
  save them.
- Build workflows do not create branches or commits without separate authority.
- A fresh final review covers production code, tests, and any fixes at the same
  final candidate.
- Trigger evaluation runs through `codex exec` and restores any temporary skill
  installation before returning.

## Common workflow

```text
business-review? -> to-prd -> create-tasks -> implement -> code-review
                                      \
                                       -> break-fix after the app is runnable
```

The domain skills are independent: use `appstore-review` for compliance and
`appstore-seo` for discovery/conversion. `rpg-persona` can consume personas from
`business-review` when they were explicitly saved.

## Validation

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/<name>
python3 -m py_compile evals/trigger_race.py
python3 evals/trigger_race.py --help
```

Trigger fixtures live under `evals/`. Run them from a realistic disposable
repository; selection depends on repository context.

## Installation

After explicitly authorizing publication and installation, publish this branch,
install individual `skills/<name>` packages with `skill-installer`, and start a
new Codex session so the catalog is rebuilt. Keep the repository as the authoring
source; do not edit installed copies under `${CODEX_HOME:-$HOME/.codex}/skills`.
