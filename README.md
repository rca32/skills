# Codex 스킬 모음

제품 기획, 개발, 테스트, 코드 리뷰에 활용할 수 있는 Codex 스킬 모음입니다.
각 스킬은 `skills/` 아래에서 관리하며, Codex 네이티브 하위 에이전트와
저장소 권한 규칙을 바탕으로 작업합니다.

이 프로젝트는 `.codex/config.toml`에서 GPT-6 Astra(`gpt-6-astra`)를 기본 모델로
설정합니다. 이 저장소를 신뢰하도록 설정한 뒤 새 Codex 세션을 시작하면 적용됩니다.
CLI에서 모델을 명시하면 해당 설정이 우선합니다. 다른 프로젝트에 설치한 스킬은
그 프로젝트의 모델 설정을 따릅니다. 자세한 내용은 공식
[Codex 설정 문서](https://developers.openai.com/codex/config-basic/)를 참고하세요.

## 제공 스킬

| 스킬 | 용도 |
| --- | --- |
| `break-fix` | 실행 중인 로컬·개발·스테이징 앱에서 허가된 공격 관점 테스트를 수행하고, 요청에 따라 수정까지 반복합니다. |
| `bro` | 사용자가 명시적으로 요청하면 이전 답변을 쉬운 말로 다시 설명합니다. |
| `business-review` | 구매자 페르소나, 이상적인 고객군(ICP), 포지셔닝, 가격, 제품 경험을 검토합니다. |
| `code-review` | PR, 브랜치, 커밋 범위 또는 작업 트리 변경 사항을 읽기 전용으로 리뷰합니다. |
| `complexity-optimizer` | 코드 복잡도를 분석하고 기존 동작을 유지하면서 성능을 최적화합니다. |
| `create-tasks` | 저장소를 심층 분석해 구체적인 개발 및 QA 작업 목록을 만듭니다. |
| `first-principles` | 사용자가 명시적으로 요청하면 중요한 제품·기술·프로세스 결정을 근본 원리부터 재검토합니다. |
| `implement` | Codex 네이티브 도구로 조사, 요구사항 확인, 계획, 병렬 구현, 테스트, 리뷰, 수정을 조율합니다. |
| `to-prd` | 요구사항을 바탕으로 제품 요구사항 문서(PRD)를 작성하거나 기존 구현에서 요구사항을 역으로 도출합니다. |

## 구성 및 동작 원칙

- 각 패키지에 Codex용 `agents/openai.yaml` 메타데이터를 포함합니다.
- 프런트매터 설명을 Codex 스킬 카탈로그에 맞게 간결하게 작성했습니다.
- `implement`는 Codex 네이티브 하위 에이전트와 선택적 `CODEX_AGENTS.yml` 설정을
  사용합니다. 다른 코딩 에이전트 CLI를 셸에서 호출하지 않습니다.
- 분석 및 초안 작성 스킬은 사용자가 저장을 요청한 경우에만 저장소에 파일을 씁니다.
- 구현 작업에서 브랜치 생성과 커밋은 별도 허가가 필요합니다.
- 최종 리뷰는 동일한 최종 변경 상태를 기준으로 제품 코드, 테스트, 수정 사항을 새롭게 검토합니다.
- 트리거 평가는 `codex exec`로 실행하며, 임시로 설치한 스킬은 종료 전에 원래 상태로 복원합니다.

## 일반적인 작업 흐름

```text
business-review(선택) -> to-prd -> create-tasks -> implement -> code-review
                                                        \
                                                         -> break-fix(앱 실행 가능 시)
```

## 검증

아래 명령에서 `<name>`을 검증할 스킬 이름으로 바꾸세요.

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/<name>
python3 -m py_compile evals/trigger_race.py
python3 evals/trigger_race.py --help
```

트리거 평가 데이터는 `evals/`에 있습니다. 스킬 선택은 저장소 맥락에 영향을 받으므로
실제 작업 환경과 유사한 일회용 저장소에서 평가하세요.

## 설치

사용자가 게시와 설치를 명시적으로 허가한 뒤 이 브랜치를 게시하고,
`skill-installer`로 개별 `skills/<name>` 패키지를 설치하세요.
설치 후에는 새 Codex 세션을 시작해 스킬 카탈로그를 갱신하세요.
원본 수정은 이 저장소에서 수행하며,
`${CODEX_HOME:-$HOME/.codex}/skills` 아래의 설치본을 직접 편집하지 마세요.
