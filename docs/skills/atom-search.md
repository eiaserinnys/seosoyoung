---
title: atom-search
description: 'atom 지식 베이스 검색 프로토콜. "atom에서 찾아줘/검색해줘" 요청 시 트리 목차를 뒤지기 전에 먼저 따른다. search_cards
  BM25 한계를 쿼리 재작성으로 극복한다.

  '
tags: []
source_path: skills/atom-search
id: pub_24c83f67c031
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.816Z'
---

# atom 검색 프로토콜

## 핵심 원칙

atom의 `search_cards`는 PostgreSQL `websearch_to_tsquery`와 `ts_rank` 기반 BM25 어휘 매칭 검색이다. 어휘가 다르면 의미가 맞아도 0건이 나오므로, 검색 결과가 없을 때는 atom에 없다고 단정하기 전에 쿼리를 재작성한다.

## 4단계 프로토콜

### 1단계: 자연어 쿼리

```python
mcp__atom__search_cards(query="여러 작업을 한번에 처리", limit=10)
```

관련 결과가 충분하면 종료하고, 0건이거나 의도와 무관하면 2단계로 넘어간다.

### 2단계: 키워드 추출과 OR 확장

자연어에서 기술 용어와 도메인 어휘를 추출해 동의어를 `OR`로 묶는다.

```python
mcp__atom__search_cards(query="트랜잭션 OR 원자적 OR 일괄", limit=10)
```

- 증상형 표현 -> 구현 기전(예: "트리뷰 안 보임" -> `모바일 레이아웃`, `반응형`)
- 의역 자연어 -> 기술 용어(예: "한번에 처리" -> `트랜잭션`, `batch`, `원자적`)

### 3단계: 상하위 개념 양방향 확장

- **추상 -> 구체**: 목적 서술을 구현 함수, 파라미터 어휘로 내린다(`journal_limit OR compile 제외`).
- **구체 -> 추상**: 구체 용어를 상위 개념, 설계 어휘로 올린다(`원자적 OR 트랜잭션 OR 일괄 작업`).

### 4단계: 서브트리와 `node_path` 필터링

결과가 너무 많거나 특정 맥락(작업 이력, 실수 사례 등)으로 좁혀야 할 때 `root_node_id` 파라미터와 결과의 `node_path` 배열로 필터링한다.

```python
mcp__atom__search_cards(query="SSE 재연결", root_node_id="{실수 사례 node_id}", limit=10)
```

## 광범위 탐색 전략

넓은 범위를 탐색하거나 `search_cards`를 키워드만 바꿔 5회 이상 반복하게 되면 상위 노드 조망으로 전환한다.

1. 관련 상위 노드 2~3개를 `compile_subtree(depth=2)`로 조망
2. 관련 노드만 `compile_subtree(depth=3)` 또는 `get_card`로 상세 확인
3. `search_cards`는 위치 불명 키워드 보충용으로만 사용

## 실패 시 대안 경로

3단계까지 관련 카드가 없으면 목적에 맞는 아래 도구로 반드시 이어간다(찾을 수 없음으로 종료 금지).

| 목적 | 대안 도구 |
|---|---|
| 코드 구현, 함수, 흐름 확인 | `code-explorer` 에이전트 |
| 서비스 런타임 상태(포트, 설정, 엔드포인트) | soulstream `reflect_service` (cogito) |
| 기획, 작업 문서, 시놉시스 | 세렌디피티 `search_pages` |
| 프로덕션 로그와 배포 상태 | `mcp__haniel__haniel_read_logs` |

## 주의사항

- OR 확장 시 원본 의도에서 벗어나지 않도록 의미 일치를 확인한다.
- 결과 10건 이상이면 상위 5건만 요약하거나 `root_node_id`로 좁힌다.
- 카드 생성 전 중복 확인에도 이 프로토콜을 사용한다. 이 스킬은 검색 전용이다.

