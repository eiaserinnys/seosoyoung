---
title: atom-cards.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules-extra/atom-cards.md
id: pub_46a83314b3ed
category: rule
subcategory: extra
updated_at: '2026-12-01T17:30:41.473Z'
---

# atom 카드 ID 인용 규칙

atom MCP의 카드와 노드 UUID를 위임문, 분석 캐시, 업무 항목, 규칙, 코드 주석에 인용할 때 적용한다.

## 직접 조회 검증

인용하는 모든 atom UUID는 작성 직전 `get_node`, `get_card`, `search_cards`로 직접 검증한 값만 사용한다. 작업 기억이나 다른 세션이 쓴 컨텍스트에서 검증 없이 옮겨 적지 않는다.

UUID는 지식 베이스 조회 도구로 검증한다.

- `atom`: `mcp__atom__get_node`, `get_card`, `search_cards`

prefix가 어긋나면 "Node not found"가 반환되므로, 오인용을 의심하기 전에 인스턴스부터 확인한다.

관련 실수 사례: atom 트리 `실수 사례 > atom 카드 ID fabrication`.

