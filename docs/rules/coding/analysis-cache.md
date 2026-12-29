---
title: analysis-cache.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules/analysis-cache.md
id: pub_e18151b78323
category: rule
subcategory: coding
updated_at: '2026-12-01T17:27:42.839Z'
---

# 분석 캐시 규칙

탐색 비용이 큰 작업(코드 분석, 브랜치 비교)의 결과를 **폴더당 마크다운 문서 1개**에 누적해 컴팩션 후에도 다른 세션이나 노드에서 재탐색 없이 이어간다. 캐시는 소모품이며 오래 갈 구조적 사실은 atom 트리로 승격한다.

## 정본 단위

- 같은 폴더의 모든 위임 세션이 하나의 캐시 문서를 공유하고 자기 주제 섹션을 덧붙인다. 최초 사이클이 `create_markdown_document(folder_id=..., title="분석캐시 {폴더 slug}", body)`로 만든다. 폴더 업무와 무관한 단발 분석만 `분석캐시 {YYYYMMDD-HHMM} {slug}`로 따로 만든다.
- 다른 폴더의 캐시는 복사하지 않고 `document_id`로만 인용한다.

## 덧붙임 규율

- 섹션 헤더에 기준 커밋 스탬프를 적는다: `## {주제} (기준 {sha7}, {YYMMDD})`.
- 최신 `version` 확보 -> 자기 섹션만 추가/수정 -> `update_markdown_document(document_id, expected_version, body)`. 충돌 시 재독 후 재적용한다.
- 상한은 약 30K자다. 머지된 오래된 섹션은 3~5줄로 압축하고, 반복 재발견되는 구조적 사실은 atom으로 승격한 뒤 포인터만 남긴다.
- 저장 직전 상한을 넘으면 저장 세션이 같은 쓰기에서 머지된 오래된 섹션을 먼저 압축한다(자기 섹션만 수정 규칙의 예외). 압축할 머지된 섹션이 없거나 압축 후에도 넘으면 미머지 섹션을 줄이지 않고 그대로 저장한다.
- 포함: 분석 대상, 핵심 발견(파일+라인), 구조적 결론, 핵심 스니펫. 제외: diff 전문, 전체 파일, 중간 추론.

## 사용 흐름

1. 분석 전: 위임 프롬프트의 locator나 현재 폴더의 기존 캐시를 도구 호출 전에 읽는다. 기존 섹션 영역은 재탐색하지 않고 증분만 본다. 며칠 이내 같은 영역이면 재사용, 스탬프 이후 대규모 변경이면 부분 재분석 후 갱신, 다른 도메인이면 새 섹션으로 적고 판정을 1줄 남긴다.
2. 분석 후: 대화 컨텍스트에만 남기지 않고 즉시 자기 섹션으로 저장한다.
3. 보고: `document_id`를 보고한다. 카드 담당 세션이면 카드 `brief`에도 적고, 카드 소속 작업 세션은 카드 도구를 쓰지 않으므로 응답 본문에만 적는다. spec-reviewer, code-reviewer 같은 sub-agent 호출 시에도 `document_id`(없으면 "분석 캐시: 없음")를 프롬프트에 넘긴다.

## 라이브러리 동작 검증

협업, 실시간, 인증, 상태 동기화처럼 라이브러리 내부 동작이 결과를 좌우하는 영역(yjs/hocuspocus, OAuth, zustand/react-query, socket.io/SSE)은 public API 시그니처(`d.ts` 라인), 라이브러리가 자동 처리하는 lifecycle, 내부 broadcast/subscribe 메시지를 캐시에 적어 중복 구현을 막는다.
