---
title: mistake-record
description: '실수·사고·안티패턴을 atom ''실수 사례''에 기록한다. "실수 기록", "복기해서 atom에" 요청 시, 사고 원인이
  규명되어 재발 방지가 필요하면 자발적으로 사용한다.

  '
tags: []
source_path: skills/mistake-record
id: pub_653fbc9a7d57
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.398Z'
---

# 실수 사례 기록

작업 중 드러난 실수, 사고, 안티패턴을 atom '실수 사례' 트리에 원자적 knowledge 카드로 기록하는 절차다. 카드 작성 원칙은 `atom-zettelkasten` 스킬을 따른다.

## 기록 귀속 경계

- **실수 사례 (`mistake-record`)**: 특정 작업에서 발생한 개별 실수 경위, 실패 원인, 올바른 절차, 추적 단서를 기록한다.
- **설계 근거와 실측 기록 (`rules-rationale`)**: 규칙이나 스킬의 설계 배경, 트레이드오프, 실측 수치, 해제 조건처럼 재참조가 꼭 필요한 근거는 상시 주입되지 않는 `rules-rationale`에 둔다.
- **활성 규칙과 스킬 (`rules`, `skills`)**: 반복 실수를 정본으로 승격할 때 사건 경위, 날짜(`26xxxx`), 카드 번호(`#xxxx`), 복수 사례를 옮기지 않고 그 사건이 드러낸 일반 원칙과 제약 조건 한 문장으로만 정식화한다.

## 라우팅

실수가 특정 프로젝트의 코드, 구조, 운영 관행과 직결되면 해당 프로젝트 트리, 프로젝트 무관 일반 실수면 루트 '실수 사례' 트리에 기록한다. 애매하면 구체적인 프로젝트 쪽을 우선한다.

### 프로젝트 루트 node_id

| 프로젝트 | 루트 node_id |
|---|---|
| soulstream | <PROJECT_NODE_ID> |
| seosoyoung | <PROJECT_NODE_ID> |
| seosoyoung-plugins | <PROJECT_NODE_ID> |
| atom | <PROJECT_NODE_ID> |
| <SAMPLE_PROJECT> | <PROJECT_NODE_ID> |
| 기타 프로젝트(haniel 등) | `project` 루트에서 `list_children` 조회 |

### 루트 '실수 사례' (프로젝트 무관)

- node_id: <PRIVATE_NODE_ID>

## 절차

### 1. '실수 사례' 구조 카드 확보

프로젝트 트리 선택 시 `list_children(parent_node_id=<프로젝트 루트>)`로 '실수 사례' `structure` 카드 유무를 확인한다. 없으면 새로 생성한다(전역 실수 사례 루트는 이미 존재하므로 생략).

### 2. 중복 확인

생성 전 해당 '실수 사례' 트리 하위 카드 제목을 훑는다. 같은 실수가 이미 있으면 새 카드 대신 기존 카드에 "재발: <세션 ID>"를 추가하거나 사용자에게 갱신 여부를 확인한다. 반복 발생은 atom `에이전트 > 공통 > rules|skills`로 일반 원칙을 승격할 신호이므로 사용자에게 제안한다.

### 3. knowledge 카드 생성

하나의 실수는 하나의 카드로 분리한다(원자성).

- **title**: 검색과 재발 방지에 쓸 수 있는 구체적 한 줄(예: "워크트리에서 prod venv로 pip install -e").
- **tags**: 도구, 영역, 실수 유형 중심(예: `["venv", "worktree", "incident"]`).
- **references**: 연관 규칙, PR, 세션 ID가 있으면 연결.
- **content**: 아래 네 절만 사실 위주로 짧게 작성한다.

```markdown
## 무엇을
{잘못된 행동 또는 판단}

## 왜 잘못
{초래한 결과와 위반한 원칙/규칙}

## 어떻게 했어야
{올바른 절차와 명령/패턴 1줄}

## 발견 경위
{세션 ID, 증상, 재발 매칭 단서}
```

### 4. 보고

생성된 카드의 부모 트리 위치와 제목을 짧게 보고한다. 유사 카드가 이미 존재하면 함께 알린다.

