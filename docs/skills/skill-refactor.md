---
title: skill-refactor
description: '이미 있는 스킬과 그 스킬을 부르거나 베껴 쓴 스킬 묶음을 링크 블록(call, include, pick) 구조로 다시 짠다.
  골격 스킬, 하위 스킬, 카탈로그로 나누고 호출부에 흩어진 매개변수와 복사된 절을 정본 하나로 모은다. "스킬 리팩터링", "이 스킬 나눠 줘",
  긴 스킬이나 여러 스킬에 복사된 절을 동적 링크로 정리하라는 요청, 주간 검토에서 나누기가 승인됐을 때 사용한다.

  '
tags:
- skill
- common-skill
- skill-refactor
- skill-body
source_path: skills/skill-refactor
id: pub_0299f26567d6
category: skill
subcategory: common
updated_at: '2026-12-06T03:37:12.897Z'
---

# skill-refactor

기존 스킬 하나와 그 스킬을 부르거나 내용을 복사해 쓴 연관 스킬 묶음을 링크 블록과 LEAN 구조로 재구성한다. 본문 초과(W104), 절 복사(W103), 호출부의 명령/매개변수 중복, node_id 직접 참조(W101), 배경/사례 누적 비대화가 대상이다.

새 스킬 신설은 스킬 제작 스킬, 전체 주간 점검은 주간 검토 스킬이 맡는다. 주간 검토에서 승인을 받거나 사용자가 직접 지시하면 시작한다.

링크 블록 동작과 판단 기준은 아래 정본을 따른다.

```link
include: skill-link-blocks
```

## 0. 준비

- 작업 폴더 `$W`는 `$SCRATCH_WORKSPACE_DIR/.local/tmp/refactor-<대상 스킬>`이며, 하위에 `new/`(신규 노드)와 `edit/`(기존 노드)를 둔다.
- 사용 도구:

```bash
L="$AGENT_COMMON_FILES_DIR/skills/skill-creator/scripts/skill_lint.py"
E="$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/atom_card_edit.py"
C="$AGENT_COMMON_FILES_DIR/skills/catalog-creator/scripts/catalog_check.py"
```

- 담당 카드가 있으면 진단과 설계를 노트에 남기고 결과는 확인 항목에 단다.

## 1. 진단

```bash
python3 "$L" --dump-registry "$W/before-registry.json" --out "$W/before-lint.md"
python3 "$E" grep --registry "$W/before-registry.json" <대상 이름> <대상 본문의 핵심 문구>... <대상이 가리키는 정본의 node_id 앞 8자>
```

- grep 결과로 묶음을 확정한다(대상 이름 언급, 절 복사, 정본 node_id/제목 참조).
- 대상 본문의 각 절을 아래 다섯 가지 중 하나로 분류한다.

| 절의 성격 | 처리 |
|---|---|
| 순서, 단계 전환 기준, 갈래별 매개변수, 현행 제약과 예외 경계 | 대상 스킬(골격)에 LEAN하게 유지 |
| 단계에서 읽고 따르는 정적 참조(10행 이상 또는 1,500자 이상 표, 어휘, 프리셋) | 카탈로그로 분리해 `include`(같은 축 대안 선택이면 `pick`) |
| 후속 단계, 별도 재실행 단계, 타 세션 위임 절차 | 새 스킬로 분리해 `call` |
| 다른 스킬이나 rules에 이미 정본이 있는 내용 | 삭제하고 해당 정본을 `include`(필요 절) 또는 `call` |
| 과거 사고 경위, 회고 서사, 도입 배경, 날짜/카드 번호, 취소선 이력, 복수 사례 | 삭제가 기본. 재참조가 꼭 필요한 설계 근거/실측 기록만 `rules-rationale`로, 실수 사례는 mistake-record로 분리 |

- 호출부별 중복(매개변수, 실행 명령, 복사 절, node_id 직접 참조)을 표로 정리한다.
- 정본이 `load_skill` 이름 공간 밖(에이전트 rules 등)에 있으면 포인터 카탈로그를 계획한다. 주요 실행 프로필에 이미 상시 주입되는 정본인지 atom 「에이전트 프로필 atom_contexts 구성 방법」으로 확인하고, 상시 주입되면 필요한 절만 `include`한다.

## 2. 설계

진단 표와 설계(신규 스킬과 카탈로그 이름, 블록 위치, 호출부 변경, 미실행 항목과 사유)를 먼저 확정한 뒤 수정한다.

- 골격 스킬에는 단계 표(단계, 주체, 작업, 전환 기준)와 갈래별 매개변수 표를 두고, 호출부는 해당 열만 지목해 값을 중복 적지 않는다. 호출부 고유 값만 남긴다.
- 여러 단계에 걸친 규칙은 골격 스킬 절 하나에 두고 필요한 다른 스킬이 그 절만 `include`한다.
- `include` 대상 문서와 절에는 `include`와 `pick`을 두지 않는다(`call`만 허용).
- 한 스킬 안에서 한 카탈로그는 블록 하나에만 둔다(W109 방지).
- 스크립트 폴더는 옮기지 않는다. 스크립트가 다른 스킬 폴더에 있으면 엔트리 `notes`에 적는다.
- rules 카드는 옮기지 않고 포인터 카탈로그로 가리킨다.
- 단순 안내 문장(호출이 아닌 언급)은 백틱 없이 쓰고, 실제 호출 자리는 `call` 블록을 쓴다.
- 선택 대안이 몇 행뿐이면 `pick` 카탈로그로 쪼개지 않는다.

## 3. 새 스킬과 카탈로그 만들기

엔트리는 아래 두 스키마를 따른다.

```link
include: skill-creator
section: "스킬 엔트리 카드 스키마"
```

```link
include: catalog-creator
section: "3. 카탈로그 엔트리 YAML 스키마 (depth-1 structure 카드)"
```

`$W/new/<이름>.md`(본문)와 `$W/new/<이름>.entry.yaml`(엔트리, `body_node_id: PENDING` 1줄 포함)을 작성해 생성한다. 도구가 엔트리와 본문을 만들고 `PENDING`을 본문 `node_id`로 치환한 뒤 재조회로 검증한다.

```bash
python3 "$E" create --dir "$W/new" --kind catalog --source-ref "soulstream:card:<카드 ID>" <카탈로그>...
python3 "$E" create --dir "$W/new" --kind catalog --body-node <기존 카드 node_id> <포인터 카탈로그>
python3 "$E" create --dir "$W/new" --kind skill --source-ref "soulstream:card:<카드 ID>" <스킬>...
```

- 새 노드는 기존 스킬 수정 전에 만든다(`include` 실패 방지). 생성된 ID는 `$W/new/<이름>.created.json`에 기록된다.

## 4. 기존 본문과 엔트리 고치기

```bash
python3 "$E" dump --entry --dir "$W/edit" --registry "$W/before-registry.json" <이름>...
python3 "$E" diff --dir "$W/edit"
```

- 긴 본문은 재타이핑하지 않고 `str.count == 1` 확인 뒤 `str.replace`하는 Python 스크립트로 바꾼다.
- 블록으로 연결한 이름은 엔트리 `uses`에서 제거(I203)하고, 본문에서 빠진 `uses`도 제거한다(W102).
- 수정 파일에 금지 문자(중간점, 롱 하이픈, Horizontal Rule `---`, "박다" 동사 계열)와 불필요한 날짜/카드 번호가 없는지 확인한다.

## 5. 쓰기 전 린트

수정분과 신규 노드를 합친 overlay 레지스트리로 먼저 린트한다.

```bash
python3 "$E" overlay --dir "$W/new" --registry "$W/before-registry.json" --out "$W/overlay-new.json"
python3 "$E" overlay --dir "$W/edit" --registry "$W/overlay-new.json" --out "$W/overlay.json"
python3 "$L" --registry-json "$W/overlay.json" --out "$W/overlay-lint.md"
```

- 오류 0(특히 E007, E008, E010)과 신규 경고 0일 때만 기록한다.

## 6. 쓰기

```bash
python3 "$E" push --dir "$W/edit"            # 미리보기
python3 "$E" push --dir "$W/edit" --write    # 스냅샷 대조 뒤 기록 및 재조회 검증
```

- 「건너뜀」이 나오면 타 세션 수정이 있었으므로 다시 `dump`해 병합한 뒤 4단계부터 재실행한다.

## 7. 실물 검증

```bash
python3 "$L" --dump-registry "$W/after-registry.json" --out "$W/after-lint.md"
python3 "$C" --scan-all
```

- 린트 오류 0과 경고 감소(「여러 스킬에 복사된 절」 표 포함)를 대조한다.
- 수정 및 신규 스킬마다 `load_skill`을 `probe_intents`(없으면 대표 요청 1문장)로 호출해 4가지를 확인한다: `warnings` 비어 있음, `include` 절과 출처 node 일치, 삭제 대상 문구 0회, `total_chars` 수치.
- 펼친 글이 15,000자를 넘는 스킬은 확인 항목과 기대 횟수를 적어 하위 에이전트에 검증을 맡기고 표로 받는다.
- 실제 작업 끝단 실행을 하지 않았으면 미확인 범위로 보고한다.

## 8. 보고와 되돌리기

- 전후 보고서 1건(구조도, 원문 글자 수와 `load_skill` `total_chars` 비교표, 정본 통합 표, 미실행 항목과 사유, 검증 결과)을 카드에 첨부한다.
- `push --write` 후 `$W/edit/*.orig.*`는 새 판으로 갱신되므로 이전 원문은 `$W/before-registry.json`(각 항목 `body`, `entry`)에, 신규 노드 ID는 `$W/new/*.created.json`에 있다.

