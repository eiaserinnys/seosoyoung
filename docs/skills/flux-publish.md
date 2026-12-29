---
title: flux-publish
description: 'Flux(workspace runtime)에 구조화 world state를 typed patch로 발행하고 렌더 확인, Pages
  정적 스냅샷까지 잇는다. "flux 발행", "표/매트릭스 발행" 요청 시 사용. HTML 카드 생성은 flux-card.

  '
tags:
- skill
- common-skill
- flux-publish
source_path: skills/flux-publish
id: pub_fb81746568e4
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:52.103Z'
---

# flux-publish

Flux workspace에 구조화된 상태를 발행하고 필요 시 Pages 정적 스냅샷까지 갱신한다. DB 상태가 정본이고 HTML은 Flux 렌더러가 만든 투영물이다.

## 언제 사용하는가

- Flux workspace runtime, 구조화 world state, 발행 스냅샷이 필요할 때
- 행x열 매트릭스, 비교표, 캐릭터x구간 반응표를 Flux로 공유할 때
- `<workspace-slug>`처럼 Flux 렌더 백엔드를 거치는 공개 화면을 갱신할 때

단순 임시 HTML 다이어그램은 `html-diagram` 또는 `html-make`를 사용한다.

## 입력

- 대상 workspace slug, 문서 `pageKey`, `baseRevision`(또는 현재 workspace state 조회 결과)
- 추가/수정할 `cards`, `documents`, `tabs`, `blocks` 의미 데이터
- view layout primitive: `card`, `collection`, `timeline`, `map`, `grid` 등
- Pages 스냅샷 발행 여부와 공개 URL 정책

## 절차

1. 현재 workspace state를 Flux API 또는 MCP로 조회한다(`baseRevision` 추측 금지).
2. 원본 자료를 도메인 카드와 view layout 카드로 나눈다(HTML 문자열, 마크다운 렌더 결과, 임의 DOM 조각 입력 금지).
3. typed patch op(`upsertCard`, `mergeCardPayload`, `upsertDocument`, `upsertDocumentTab`, `upsertDocumentBlock`, `updateBlockProps`)를 작성해 제출한다(Zod 검증 및 revision conflict 통과 필수).
4. 렌더 결과(문서 fragment 또는 공개 페이지 HTML)에서 텍스트, `block id`, primitive class를 확인한다.
5. Pages 스냅샷이 필요하면 Flux 렌더 HTML을 Pages 발행 경로로 넘긴다(직접 만든 HTML 우회 업로드 금지).

## `matrix`/`grid` 발행 경로

행x열 표는 `grid` primitive를 사용한다. 열/행 헤더, 셀 값, 정렬은 view layout과 데이터 카드에서 오며 특정 도메인 필드명이나 CSS class를 하드코딩하지 않는다.

권장 view layout:

```json
{
  "primitive": "grid",
  "title": "$matrix.title",
  "tag": "$matrix.tag",
  "rows": "$matrix.rows",
  "columns": "$matrix.columns",
  "rowHeader": { "heading": "대상", "value": "$row.name", "note": "$row.group" },
  "cell": { "value": "$cell.value", "note": "$cell.note", "tone": "$cell.tone" },
  "empty": ""
}
```

권장 데이터 모양:

```json
{
  "id": "sample-matrix",
  "title": "샘플 비교표",
  "columns": [
    { "id": "act1", "label": "Act 1", "align": "start" },
    { "id": "act2", "label": "Act 2", "align": "center" }
  ],
  "rows": [
    {
      "name": "캐릭터명",
      "group": "소속 또는 축",
      "cells": {
        "act1": { "value": "반응 요약", "note": "근거", "tone": "tone-cool" },
        "act2": { "value": "반응 요약", "note": "근거" }
      }
    }
  ]
}
```

## 주의사항

- HTML이나 마크다운을 직접 올리지 않고 Flux 상태 정본과 fixed primitive 렌더러를 거친다.
- `baseRevision` 충돌 시 현재 state를 다시 읽고 patch를 재작성한다.
- `grid` primitive가 미배포된 운영 환경에서 Haniel reload를 자동 실행하지 않는다(코드 머지와 배포 승인은 사용자에게 분리 요청).
- 공개 Pages 스냅샷은 투영물이므로 정정은 Pages 파일이 아니라 Flux patch로 한다.
- `<workspace-slug>` 원천 데이터 변경은 `<workspace-slug>` 백엔드 절차를 따른 뒤 Flux 렌더 상태를 갱신한다.

## 완료 보고

- Flux workspace slug / document `pageKey`, resulting revision(또는 conflict)
- 생성/수정한 card kind/id와 block id, 사용 primitive(`grid` 여부)
- 렌더 확인 결과 및 Pages 스냅샷 URL(또는 미발행 사유)

