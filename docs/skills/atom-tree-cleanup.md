---
title: atom-tree-cleanup
description: 'atom 지식 트리 구조 점검·정리 — stale 식별, 오배치 카드 이동, 그루핑, 재정렬. "트리 정리", "atom
  구조 점검" 요청 시 사용. 심층 그루밍은 초안→Opus 검증→실행 파이프라인을 쓴다.

  '
tags:
- skill
- common-skill
- atom-tree-cleanup
- skill-body
- SKILL.md
source_path: skills/atom-tree-cleanup
id: pub_e5fcdc08a9af
category: skill
subcategory: common
updated_at: '2026-12-26T21:38:20.289Z'
---

# atom 트리 정리

atom 지식 트리의 구조 품질을 점검하고 정리하는 워크플로우다.

## 시작 전 필수: 그루밍 가이드 숙지

작업 전에 `atom > 지식 > 그루밍 가이드` 전체를 읽어 최신 원칙을 파악한다.

```python
mcp__atom__compile_subtree(
  node_id="<PRIVATE_NODE_ID>",
  depth=10
)
```

## 핵심 원칙

트리는 처음부터 끝까지 책처럼 자연스럽게 읽혀야 한다.

1. **문제 정의와 동기**
2. **기본 개념과 원칙**
3. **구체적 패턴과 사용법**
4. **고급 패턴과 엣지 케이스**
5. **레퍼런스와 참고 자료** (항상 뒤쪽 배치)

구조 노드 이름은 기법명이 아니라 문제나 역할 기준으로 짓는다(예: "Zustand" 대신 "구독 범위 최적화"). 단, 명시적 도구 비교 카드("SWR vs TanStack Query")는 예외로 허용한다.

## 워크플로우

### 1단계: 트리 개관 확보

```python
compile_subtree(node_id, titles_only=true, depth=3~4)
```

개별 본문 확인이 필요하면 `get_card`로 조회한다.

### 1.5단계 (선택): 카드 크기 스캔

과도하게 긴 knowledge 카드(여러 개념 혼재 후보)를 찾을 때 실행한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/atom-tree-cleanup/scripts/scan_heavy_cards.py" <node_id> [--threshold 300] [--depth 10]
```

임계값 초과 카드 중 여러 개념이 섞인 카드는 `structure` 카드와 자식 `knowledge` 카드로 분해한다(다른 맥락으로 옮겨도 혼자 이해되는지 기준, atom-zettelkasten 원자성 원칙).

### 2단계: 문제 식별 및 제안

- **stale 항목**: 완료된 수정이 "이슈"에 잔존, 특정 시점 스냅샷이 아키텍처 지식과 혼재, 코드 변경으로 무효화된 정보.
- **잘못 배치된 항목**: 타 프로젝트 소속 카드, 아키텍처 지식과 운영 팩트 혼재.
- **구조 개선** (숫자가 아닌 의미 단위로 그루핑 판단):
  - `knowledge -> knowledge` 자식 관계(원자성 위반)
  - 자식이 없는 빈 `structure` 카드(제거 대상)
  - `structure` 자식 과밀(의미 단위 그루핑 탐색)
  - 비논리적 섹션 순서(일반에서 구체, 아키텍처 -> 개발 -> 운영 권장)
  - 레퍼런스/비교/생태계 목록의 본론 앞 배치

발견한 문제를 번호를 매겨 사용자에게 제시하고 동의를 받은 뒤 실행한다.

### 3단계: 정리 실행

#### Position 관리 원칙 (공통)

`position`은 ordinal index가 아닌 DB sort key(raw 값)다. 기존 노드 값 체계가 제각각이므로 숫자를 가정하거나 `"9000"` 같은 고정값을 쓰지 않는다.

1. `list_children(parent_node_id)`로 기존 자식 `position`을 먼저 조회한다.
2. 임시 배치(`creates` 또는 타 부모 `moves`): 해당 부모의 **기존 max + 1000 이상** 값을 사용한다.
3. 최종 재정렬: `100, 200, 300, ...` 간격으로 개별 `move_node`를 호출한다.

#### 구조 변경: `batch_op`

`structure` 신설, 타 부모로 이동, 삭제는 `batch_op`로 원자 처리한다.

```python
batch_op(
  creates=[
    {"temp_id": "new-group", "card_type": "structure", "title": "...",
     "parent_node_id": "...", "position": <기존 max + 1000 이상>}
  ],
  moves=[
    {"node_id": "...", "parent_temp_id": "new-group", "new_position": 100},
    {"node_id": "...", "new_parent_node_id": "other-tree-id", "new_position": <대상 부모 max + 1000>}
  ]
)
```

- **moves 필수 키**: 모든 항목에 `new_parent_node_id` 또는 `parent_temp_id`를 반드시 명시한다. 생략하면 현재 부모 유지가 아니라 **root로 이동**된다.
- **삭제 주의**: 삭제는 서브트리 단위로 동작한다.
  - `delete_node(node_id)`는 해당 노드와 하위 전체를 지운다. 삭제 범위 안에 정본 노드가 하나뿐인 카드는 영구 삭제되며 다른 위치 심링크도 함께 지워진다. 정본 노드가 둘 이상이거나 심링크만 있는 카드는 범위 밖에 노드가 남으면 생존한다.
  - `delete_card(card_id)`와 `batch_op`의 `deletes`는 카드를 모든 위치에서 지우고 각 위치 하위 서브트리도 함께 지운다.
  - 섹션 제거 시 남길 카드의 정본 노드를 먼저 새 위치로 옮기고 `list_children`으로 비었음을 확인한 뒤 삭제한다. 심링크 하나만 지울 때는 해당 심링크 노드에 `delete_node`를 호출한다. 삭제 전 `dry_run`으로 `deleted_card_ids`와 `deleted_link_count`를 확인하고, 참조 가능성이 있으면 `get_backlinks(card_id)`를 조회한다.

#### 같은 부모 내 재정렬: 개별 `move_node`

같은 부모 아래 순서 변경에 `batch_op` moves를 쓰면 position conflict(3회 retry 후 실패)가 난다. `move_node`를 개별 호출한다.

```python
move_node(node_id="first", parent_node_id="parent", position=100)
move_node(node_id="second", parent_node_id="parent", position=200)
```

충돌 우려가 있으면 일부 노드를 부모 `max + 9999` 임시 위치로 옮긴 뒤 순차 재배치한다.

### 4단계: 결과 검증

정리 후 `compile_subtree(titles_only=true)`로 최종 구조를 확인하고 사용자에게 보고한다.

## 보호 대상 구조 카드

project 트리의 아래 두 구조 카드는 그루밍 대상에서 제외한다.

| 구조 카드 | 용도 | 규칙 |
|---|---|---|
| **작업 이력** | 날짜별 작업 기록 | 최하단 고정, 이름과 내부 구조 변경 금지 |
| **실수 사례** | 운영과 개발 실수 기록 | 최하단 고정, 이름과 내부 구조 변경 금지 |

## 적대적 리뷰 파이프라인 (심층 그루밍)

심층 그루밍은 2단계 서브 에이전트 리뷰(초안 -> 검증 -> 실행)로 수행한다.

1. **초안 에이전트**: 그루밍 가이드 요약, `compile_subtree(titles_only=true, numbering=true)` 전문, 분석 관점, 보호 대상("작업 이력", "실수 사례" 제외)과 **정량 검증 기준**(레벨당 형제 3~7개, 단일 체인 1:1 금지, 레퍼런스 뒤쪽 배치)을 전달해 목차 초안을 받는다. 정성 기준(흐름, 의존성, 네이밍 적절성)은 검증자 독립 판단으로 남긴다.
2. **검증 에이전트**: 초안만 전달해 6개 기준(전체 흐름, 앞->뒤 의존성, 문제/역할 기준 네이밍, 형제 3~7개, 단일 체인 부재, 레퍼런스 뒤쪽 배치)으로 `통과 / 미통과` 판정을 받는다.
3. **분기**: 통과 시 실행, 미통과 시 피드백 반영 후 최대 2회 재검증. 2회 초과 미통과 시 사용자 판단 요청.
4. **최종 확인**: `compile_subtree(node_id='{노드 id}', titles_only=True, numbering=True, depth=4)`로 확인 후 보고한다.

## 논리적 순서 가이드

프로젝트 트리 권장 순서(트리 성격에 따라 유연 적용, 단 12~13번은 최하단 고정):

1. 구조/아키텍처 2. 소스 경로 3. 핵심 규칙/불변량 4. 핵심 도메인 5. 인터페이스 6. 클라이언트 7. 개발 방법 8. 테스트 9. 환경 설정 10. 현행 이슈 11. 수정 이력 12. 작업 이력(보호) 13. 실수 사례(보호)

## 대규모 트리 위임 절차

10개 이상 챕터를 동시 그루밍할 때는 원격 세션에 위임한다. 위임 프롬프트에는 그루밍 가이드 읽기 지시, 챕터 목록(node_id 포함), 핵심 원칙, 챕터별 절차(compile -> 초안 -> Opus 검증 -> 실행 -> 검증), Opus 검증 세션 생성 방법(`work-node` 사용), 보고 형식을 포함한다.


