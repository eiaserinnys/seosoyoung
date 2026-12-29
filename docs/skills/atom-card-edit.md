---
title: atom-card-edit
description: '1만 자가 넘는 atom 카드(규칙, 스킬 본문, 카탈로그, 지식 카드)를 도구 인자로 다시 치지 않고 파일로 떠서 고친
  곳만 바꾸고, 바뀐 줄을 대조한 뒤 그대로 써 되읽어 맞춘다. 긴 atom 카드를 고치거나 여러 카드, 여러 곳을 한꺼번에 고칠 때 반드시 사용한다.
  새 스킬과 카탈로그 만들기는 skill-creator다.

  '
tags:
- skill
- common-skill
- atom-card-edit
- skill-body
source_path: skills/atom-card-edit
id: pub_0b632d0a4a47
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:43.112Z'
---

# 긴 atom 카드 고치기

1만 자가 넘는 atom 카드는 MCP `update_card` 인자로 본문 전체를 다시 쳐서 고치지 않는다. 본문을 파일로 떠서 바꿀 곳만 수정하고, 변경 줄을 대조한 뒤 스냅샷 일치 확인 후 기록하고 되읽어 검증한다.

## 적용 조건

- 1만 자가 넘는 카드(규칙, 스킬 본문, 카탈로그, 지식 카드)를 고칠 때
- 짧은 카드라도 여러 곳을 한꺼번에 고치거나 같은 수정 작업을 여러 카드에 적용할 때
- 짧은 카드의 한두 줄 수정은 `update_card`에 최신 `expected_version`을 넣어 직접 반영한다

## 도구

`$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/atom_card_edit.py`를 사용한다. atom 접속은 `$AGENT_COMMON_FILES_DIR/lib/atom_client.py`가 환경변수(`ATOM_SERVER_URL`, `ATOM_API_KEY`) 또는 워크스페이스 루트 `.mcp.json`에서 읽는다. 개인 atom(`atom`) 카드만 다룬다.

```bash
E="$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/atom_card_edit.py"
D="$SCRATCH_WORKSPACE_DIR/.local/tmp/<작업 이름>"
```

`cd`로 cwd를 옮기지 않고 경로는 모두 절대 경로로 준다.

## 절차

1. **덤프**: `python3 "$E" dump --dir "$D" --node <이름>=<node_id>`(여러 장이면 `--node` 반복). `<이름>.md`(편집용), `<이름>.orig.md`(스냅샷), `<이름>.id`(카드 ID)가 생성되고 카드 version과 글자 수가 출력된다. 스킬과 카탈로그는 `--registry <레지스트리 JSON> <이름>`으로 뜰 수 있고, 엔트리 YAML은 `--entry`를 붙인다(`skill-registry-review`).
2. **편집**: `<이름>.md`만 고친다(`.orig.md` 수정 금지). 한두 곳은 Edit 도구로, 여러 곳은 바꾸기 전 대상 문자열 출현 횟수를 `str.count == 1`로 검증하는 Python 스크립트로 수정한다. 규칙과 스킬을 고칠 때는 과거 사고 경위, 배경 서사, 날짜(`26xxxx`), 카드 번호(`#xxxx`), 취소선 이력, 복수 사례를 덧붙이지 않고 현행 제약과 일반 원칙만 LEAN하게 적는다.
3. **대조와 위생 점검**: `python3 "$E" diff --dir "$D"`로 변경 줄만 확인한다. 고친 파일에 금지 문자와 어휘(중간점, 롱 하이픈, Horizontal Rule `---`, "박다" 동사 계열)와 불필요한 날짜/카드 번호가 없는지 grep한다.
4. **미리보기**: `python3 "$E" push --dir "$D"`. 스냅샷 이후 atom 카드가 바뀌어 「건너뜀」이 나오면 1단계부터 다시 떠서 합친다.
5. **기록과 되읽기**: `python3 "$E" push --dir "$D" --write`. 기록 후 되읽어 「기록 … 일치」를 확인한다. 「불일치」면 즉시 멈추고 원인을 확인한다.
6. **반영 확인**: `compile_subtree(node_id)`로 새 본문을 확인한다. 링크 블록이 있는 스킬은 `load_skill`로 열어 `warnings`가 비었는지 확인한다.

## 주의사항

- 새 스킬과 카탈로그 생성은 skill-creator 절차(같은 스크립트의 `create`)를 따른다.
- 규칙과 스킬 갱신은 이미 실행 중인 세션에는 반영되지 않으므로, 즉시 따라야 하는 세션에는 변경 내용을 직접 전달한다.

