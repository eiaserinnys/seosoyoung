---
title: atom-todo-add
description: '도구 개선 아이디어와 프로젝트 후속 작업을 atom 루트 또는 프로젝트 TODO 트리에 카드로 추가한다. 나중에 구현할 아이디어를
  남길 때 사용한다. 오늘의 개인 할 일과 날짜별 완료, 현황, 리마인더는 daily-todo다.

  '
tags: []
source_path: skills/atom-todo-add
id: pub_ea1b144fb2e4
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.731Z'
---

# atom TODO 추가

도구 개선 아이디어와 프로젝트 후속 작업을 atom TODO 트리에 `knowledge` 카드로 기록하는 워크플로우다.

오늘 할 일, 날짜별 개인 TODO, 완료 처리, 아침 리마인더는 daily-todo 스킬(`search_skills`로 조회해 발동)로 처리하며 여기로 새 카드를 만들지 않는다.

## TODO 위치

- **루트 TODO (전역)**: (다중 프로젝트, 인프라/워크플로우/스킬 전반, 귀속 불명확 작업)
- **프로젝트별 TODO**: 아래 프로젝트 루트를 `compile_subtree(node_id, depth=2, titles_only=True, include_ids=True)`로 조회해 `TODO` 노드 ID를 추출한다.

| 프로젝트 | 루트 node_id |
|---|---|
| soulstream | <PROJECT_NODE_ID> |
| seosoyoung | <PROJECT_NODE_ID> |
| seosoyoung-plugins | <PROJECT_NODE_ID> |
| atom | <PROJECT_NODE_ID> |
| <SAMPLE_PROJECT> | <PROJECT_NODE_ID> |

## 워크플로우

1. **위치 결정**: 특정 프로젝트 코드, 기능, 버그면 해당 프로젝트 TODO, 여러 프로젝트나 공통 개선이면 루트 TODO.
2. **중복 확인**: `mcp__atom__search_cards(query="작업 키워드", root_node_id="<TODO node_id>", limit=5)`로 유사 항목을 확인한다. 이미 있으면 사용자에게 알리고 추가 여부를 확인한다.
3. **현재 구조 파악**: 결정한 TODO 노드를 `compile_subtree(depth=2, titles_only=True, include_ids=True)`로 조회한다.
4. **카테고리 결정**:
   - 맞는 기존 `structure` 카테고리가 있거나, 단일 항목이거나, 전체가 평면 구조로 충분하면 카테고리 신설 없이 직접 추가한다.
   - 기존 카테고리와 명확히 다른 도메인이고 2개 이상 묶일 예정일 때만 새 `structure` 카드(`content=None`)를 먼저 만든다.
5. **지식 카드 생성**:

```python
mcp__atom__create_card(
    title="작업 제목 (<=50자, 동사+목적어)",
    content="무엇을 왜 해야 하는지 1~3문장",
    card_type="knowledge",
    source_ref="slack:{channelId}/{timestamp}",  # 슬랙 요청 시 필수, 직접 입력은 생략 가능
    parent_node_id="<카테고리 또는 TODO node_id>"
)
```

6. **보고**: 추가된 카드 제목, 위치(프로젝트와 카테고리 또는 루트 TODO), 1문장 요약을 보고한다.
7. **트리 그루밍 (구조 변화 시)**: 루트 TODO에 stale 항목이나 잘못 배치된 카드, 구조 개선 필요가 보이면 `atom-tree-cleanup` 절차로 정리한다. 단순 추가이고 구조 변화가 없으면 생략한다.

