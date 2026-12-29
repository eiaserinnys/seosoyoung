---
title: atom-zettelkasten
description: 'atom에 지식 카드를 제텔카스텐 방식으로 작성하는 방법론 가이드. atom 카드 작성·갱신·지식 구조화 시 반드시 참조하며,
  카드를 쓰는 모든 스킬이 이 원칙을 따른다.

  '
tags: []
source_path: skills/atom-zettelkasten
id: pub_f23367527749
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.484Z'
---

# atom 제텔카스텐 카드 작성 가이드

## 세 가지 원칙

1. **원자성(Atomicity)**: 카드 하나에 아이디어 하나만 담는다(1문장 이상적, 최대 3문장). 판정 기준은 "다른 맥락의 트리로 옮겨도 혼자 이해되는가"다.
2. **출처 필수(Source Attribution)**: 모든 `knowledge` 카드의 `source_ref`에 출처를 반드시 기록한다.
3. **나의 언어로(Own Words)**: 원문을 복사하지 않고 맥락 없이 읽어도 뜻이 통하도록 내 언어로 다시 쓴다.

### source_ref 형식

| 출처 | 형태 |
|---|---|
| 웹 URL | `https://example.com/path` |
| Outline 문서 | `https://wiki.domain.dev/doc/{uuid}` |
| 슬랙 메시지 | `slack:{channelId}/{timestamp}` |
| URL 없는 내부 소스 | `{소스이름}:{식별자}` |

## 카드 유형

### structure 카드 (`card_type: "structure"`)

목차, 섹션, 폴더 컨테이너다(`source_ref` 불필요). 본문은 **이 구조의 성격과 역할, 언제 여는지**를 적는다. 탐색 판정기가 본문 첫 200자(마크다운 제거 후)로 진입 여부를 결정하므로 성격과 역할이 첫 문장에 와야 한다.

- **하위 목록 열거 금지**: 자식 제목이나 주제 목록을 나열해 탐색 판정을 유도하지 않는다. 소재가 한정되지 않은 모음이면 그렇다고 적고, 용도가 한정된 구조는 그 한정을 적는다.

### knowledge 카드 (`card_type: "knowledge"`)

원자적 지식 1개를 담는다(`source_ref` 필수, 제목 50자 이하, 본문 1~3문장).

## atom MCP 도구 사용

```python
# 중복 확인
mcp__atom__search_cards(query="검색어", limit=10)

# 트리 탐색
mcp__atom__get_tree()
mcp__atom__compile_subtree(node_id="<node-uuid>", depth=3)
mcp__atom__list_children(parent_node_id="<node-uuid>")

# 생성
mcp__atom__create_card(
    title="제목 (<=50자)",
    content="내용 (1~3문장)",
    card_type="knowledge",          # 또는 "structure"
    source_ref="https://...",       # knowledge 필수
    parent_node_id="<node-uuid>",
    references=["<card-uuid>"]      # 양방향 백링크 생성
)

# 갱신
mcp__atom__update_card(
    card_id="<card-uuid>",
    content="갱신된 내용",
    source_ref="https://...",
    content_timestamp="YYYY-MM-DDTHH:MM:SS+00:00"
)

# 다중 위치 배치 (복사 대신 심링크)
mcp__atom__create_symlink(card_id="<card-uuid>", parent_node_id="<node-uuid>")
```

## 연결과 갱신 원칙

- **의미적 연결**: `references`에 연관 카드 UUID를 넣어 양방향 백링크를 생성한다.
- **다중 맥락 배치**: 카드를 복사하지 않고 `create_symlink`로 연결한다.
- **갱신과 무효화**: 내용이 바뀌면 `source_ref`와 `content_timestamp`를 함께 갱신한다. 백링크가 있는 카드는 삭제 대신 첫 줄에 `[무효화됨 YYYY-MM-DD]`를 남긴다.

## 작업 순서

1. `search_cards`로 기존 카드 중복 확인
2. 없으면 `create_card`, 있으면 `update_card`
3. 필요 시 `references` 또는 `create_symlink` 연결
4. `compile_subtree`로 반영 결과 확인

