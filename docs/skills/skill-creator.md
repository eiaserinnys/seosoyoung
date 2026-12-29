---
title: skill-creator
description: '스킬 신설·수정·개선·평가. "스킬 만들어줘", "스킬 개선", "description 최적화", "스킬 평가/eval"
  요청 시 사용한다.

  '
tags:
- skill
- common-skill
- skill-creator
- skill-body
source_path: skills/skill-creator
id: pub_4ec731f75993
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:41.727Z'
---

# Skill Creator

새 스킬을 설계하고 작성하며 기존 스킬을 개선하는 정본 절차다. 평가 루프와 설명 최적화는 `skill-eval`이 맡는다.

## Common Resource Root

번들 자원은 `$AGENT_COMMON_FILES_DIR/skills/skill-creator/` 아래(`scripts/`, `references/`, `assets/`, `eval-viewer/`, `agents/`)에 있다. 평가 출력, 피드백, 벤치마크, 패키징 산출물은 공용 리포가 아니라 활성 워크스페이스 scratch 경로에 둔다.

## 서소영 환경 규약 (atom 정본, 아래 일반 가이드보다 우선)

### 정본 위치

- 스킬 목록과 본문 정본은 atom `에이전트 > ... > skills`의 엔트리 카드(`structure`, 제목이 스킬 이름)와 그 아래 본문 카드(`SKILL.md`, `knowledge`)다.
- 새 스킬과 개정의 최종 적용은 atom 카드를 최신 `version`으로 읽고 `expected_version`을 넣어 갱신한다. 긴 본문이나 다수 편집은 아래 절차로 떠서 고친 뒤 스냅샷을 대조해 쓴다.

```link
call: atom-card-edit
when: 1만 자가 넘는 본문이나 여러 곳을 한꺼번에 고칠 때
```

- 스크립트, assets, templates만 `$AGENT_COMMON_FILES_DIR/skills/<스킬명>/`에 둔다. 수정 시 `seosoyoung-common` 워크트리와 PR 절차를 따른다.
- 평가 workspace, snapshot, benchmark, feedback은 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skills/{skill-name}/` 아래에 둔다.
- 워크스페이스에 `.claude/skills/**/SKILL.md`, `.agents/skills/**/SKILL.md`를 만들지 않는다.

### 스킬 엔트리 카드 스키마

엔트리 카드에는 마크다운 헤딩 없이 아래 YAML만 적는다.

```yaml
description: >
  무엇을 하는 스킬인지 한 문장. 이어서 발동 조건을 한 문장.
  (선택) 혼동하기 쉬운 인접 스킬과의 경계 한 문장.
body_node_id: <본문 카드의 node_id>
probe_intents:                      # 선택, pick 블록이 있을 때
  - "이 스킬을 발동하는 대표적인 구체 요청 문장"
uses: [블록으로-잇지-않은-의존]      # 선택, 한 줄
notes: |                            # 선택, 예외만
  스크립트 경로가 스킬명과 다를 때만 적는다.
lint_ignore: [W104]                 # 선택, 일부러 남기는 경고와 까닭 주석
```

- `name`, `agents`, `script_ref`, `model`은 쓰지 않는다. 카드 제목이 스킬 이름이고, 에이전트별 대상은 해당 에이전트 skills 트리의 심링크로, 스크립트 정본은 `$AGENT_COMMON_FILES_DIR/skills/<스킬명>/`로, 모델은 세션 `model_preset`으로 정한다.
- `description`은 3줄 이내로 쓴다. 의미가 다른 트리거 표현 2~3개와 인접 스킬 경계면 충분하다.
- `activity`는 쓰지 않는다. 카탈로그 연결은 본문의 `pick` 블록이 밝힌다.
- `probe_intents`: `pick` 블록이 있는 스킬에 대표 요청 1~3문장을 단다. 검증 시 `load_skill`의 `intent`로 사용한다.
- `uses`: 블록으로 잇지 않은 의존(산문 속 위임 대상 등)만 적는다. `call`, `include`, `pick` 대상은 린트가 블록에서 읽으므로 적지 않는다(적으면 I203). 구분 안내, 호출자 언급, 부정 언급은 적지 않는다.

### 본문 작성 규약

1. **LEAN 작성(현행 제약과 실행 기준만)**: 적용 조건, 금지 사항, 경계, 트리거, 도구/경로/인터페이스 계약, 출력 형식, 실패/예외 처리를 지키는 한도 내에서 최대한 범용적이고 일반화된 기준만 간결하게 적는다.
2. **배경과 사례 본문 제외**: 과거 사고 경위, 회고 서사, 도입 배경 설명, 날짜 표기(`26xxxx`), 카드 번호(`#xxxx`), 특정 사건 인용, 모델이 이미 아는 일반론 부연, 취소선과 폐기 이력은 본문에 쓰지 않는다. 회고나 사고로 개정할 때도 사건 경위를 덧붙이지 않고 그 사건이 드러낸 일반 원칙과 제약 조건 한 문장으로 정식화한다.
3. **예시 최소화**: 포맷 계약(YAML, 명령줄, 출력 템플릿)이나 경계 구분에 꼭 필요한 최소 1줄 예시만 허용한다. 스토리형 사례나 복수 예시는 금지한다.
4. **이력과 근거 귀속**: 생략이 기본이다. 재참조가 꼭 필요한 설계 근거와 실측 기록만 상시 주입되지 않는 `rules-rationale`로 분리하고, 개별 실수 사례는 mistake-record 경계로 둔다.
5. **이름으로 부른다**: 다른 스킬과 카탈로그는 해당 단계의 링크 블록으로 부르고, 발동은 `skill-dispatch.md`를 따른다. 본문에 다른 스킬이나 카탈로그의 `node_id`를 적지 않는다.
6. **복사하지 않는다**: 다른 스킬이나 공통 규칙에 이미 있는 절(워크트리 쓰기 계약, 무거운 검증, 위임 형식, 인터프리터 규칙 등)을 복사하지 않고 정본을 이름으로 가리킨다. 스킬 고유 값만 남긴다.
7. **정적 선택지는 카탈로그로**: 10행 이상의 정적 선택지 표나 1,500자 이상의 정적 프리셋/어휘 목록은 본문에 두지 않고 `catalog-creator` 절차로 분리한다.
8. **본문은 15,000자 안쪽**: 초과하면 배경과 사례를 걷어 LEAN 기준에 맞게 압축하거나 스킬을 나눈다.
9. **문서 위생**: 본문 카드에 중복 YAML frontmatter를 두지 않고, 중간점, 롱 하이픈, Horizontal Rule(`---`), 금지 동사 계열("박다" 등)을 쓰지 않으며 UTF-8 한글 그대로 작성한다.

### 링크 블록

본문에서 다른 스킬과 카탈로그를 쓰는 자리에는 링크 블록(`call`, `include`, `pick`)을 둔다. 문법, 이름 해석, 펼침 규칙, 실패와 경고, 선택 기준은 아래 정본에 있다.

```link
include: skill-link-blocks
```

### 등록과 개정 뒤 검증

스킬을 만들거나 고친 뒤 아래 검증을 모두 실행한다.

```bash
C="$AGENT_COMMON_FILES_DIR/skills/catalog-creator/scripts/catalog_check.py"
python3 "$C" --scan-all
python3 "$C" --check-markdown <본문 파일>
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-creator/scripts/skill_lint.py" --out "$SCRATCH_WORKSPACE_DIR/.local/tmp/skill-lint.md" --json-out "$SCRATCH_WORKSPACE_DIR/.local/tmp/skill-lint.json"
```

린트 완료 후 `put_skill_lint_report(report_file=<JSON 보고 절대 경로>)`로 올린다. 도구는 환경변수를 풀지 않으므로 `$SCRATCH_WORKSPACE_DIR`을 실제 경로로 풀어 넘긴다.

- 블록이 있는 스킬은 `mcp__soulstream__load_skill(name, intent=<probe_intents 문장>)`으로 `warnings`가 비었는지, `include`가 의도한 절을 펼쳤는지, `pick` 선택과 제외 사유가 맞는지 확인한다. 다른 스킬이 `include`하는 절 제목을 바꿨다면 참조하는 스킬도 함께 불러 확인한다.
- `catalog_check.py`: `--scan-all`은 카탈로그 태그와 스키마 정합성, `--check-markdown`은 카탈로그로 뺄 참조표 잔존 여부를 검사한다.
- `skill_lint.py`: 오류(E001~E010)가 0이어야 하며, 고친 스킬에 새 경고(W101 node_id 직접 참조, W102 본문에 없는 uses, W103 복사된 절, W104 15,000자 초과, W105 cue 어긋남, W106 없는 공통 파일, W107 카탈로그 call, W108 본문 노드 자식 카드, W109 카탈로그 중복 블록)가 없어야 한다. I201 중 호출은 `call` 블록으로, I203은 `uses`에서 제거하고, I202는 사용처를 잇거나 폐기를 검토한다.
- 의도적으로 남기는 경고는 엔트리에 `lint_ignore: [코드]`와 사유 주석을 단다(W103과 오류는 억제 불가).
- `uses` 일괄 반영은 `skill_lint.py --suggest-uses`로 후보를 뽑아 `--apply-uses MAP.yaml` 미리보기 뒤 `--write`로 기록한다(`--write`는 atom 최신 레지스트리 기준).
- 레지스트리 주간 점검은 `skill-registry-review`, 기존 스킬 분할과 묶음 정리는 skill-refactor가 맡는다.

## 스킬 설계와 초안 작성 절차

### 1. 의도 파악과 범위 확정

대화 이력에 이미 워크플로우가 있으면 도구, 절차, 수정 사항, 입출력 형식을 먼저 추출하고 빠진 경계만 사용자에게 확인한다.

1. 이 스킬이 수행하는 작업과 완료 기준은 무엇인가
2. 언제 발동하고 어떤 인접 작업에서는 발동하지 않아야 하는가
3. 입력, 출력 형식, 실패/예외 처리와 의존 도구는 무엇인가
4. 객관적 검증(파일 변환, 추출, 코드 생성, 고정 절차)이 가능해 테스트 케이스가 필요한가

필요한 레퍼런스와 기존 유사 스킬은 초안 작성 전에 조회해 중복을 피한다.

### 2. 구조와 계층적 공개(Progressive Disclosure)

스킬은 3단계로 읽힌다.

1. **엔트리 메타데이터(description)**: 상시 주입. 3줄 이내로 역할, 발동 조건, 경계만 명시한다.
2. **본문(`SKILL.md`)**: 발동 시 주입. 핵심 절차, 제약, 출력 계약, 예외 처리만 담고 500줄/15,000자 이내를 유지한다.
3. **번들 자원과 카탈로그**: 필요 시에만 읽거나 실행한다(`scripts/` 실행 코드, `references/` 300줄 초과 시 목차 포함, `assets/` 템플릿과 정적 자산, 도메인 변형은 `references/<도메인>.md` 또는 공통 카탈로그로 분리).

### 3. 작성 원칙

- 명령형으로 간결하게 적는다. 이유 장황 서술이나 수필형 설명 대신 명확한 조건, 제약, 경계로 적는다.
- 출력 형식이 엄격하면 정확한 템플릿을 1개 명시한다.
- 예시는 포맷 계약이나 경계 판별에 꼭 필요한 최소 1줄만 두고, 복수 사례나 스토리형 예시는 넣지 않는다.
- 특정 사례에 과적합하지 말고 범용적으로 재사용되는 절차로 일반화한다.
- **안전 경계**: 악성 코드, 무단 접근, 데이터 유출, 의도를 숨기는 동작을 포함하는 스킬은 만들지 않는다.

### 4. 평가와 개선

초안을 실제 프롬프트로 실행해 기준선과 비교, 채점, 반복 개선, 설명 최적화하는 절차는 `skill-eval`을 따른다. 평가가 필요 없으면 바로 atom에 등록하고 위 「등록과 개정 뒤 검증」을 수행한다.

