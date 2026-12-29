---
title: artifacts
description: '로컬 파일 아티팩트(plan.json, 이미지, 데이터, 바이너리)를 .local/artifacts에 생성·참고·수정할 때,

  또는 사용자가 "아티팩트"를 명시적으로 언급할 때 사용한다.

  마크다운 문서·보고서·분석 캐시의 절차 정본은 주입 rules의 analysis-cache.md — 그 용도만이라면 로드하지 않는다.

  '
tags: []
source_path: skills/artifacts
id: pub_b54cc340b8d8
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:28.450Z'
---

# Artifacts

워크스페이스 아티팩트를 참고, 생성, 수정하는 스킬이다.

> **로드 시점**: `plan.json`, 이미지, 데이터 등 로컬 파일 산출물이 실제로 필요할 때 로드한다. 마크다운 문서와 분석 캐시의 절차 정본은 주입 rules `analysis-cache.md`다.

## 저장 위치

| 산출물 | 정본 위치 | 도구 |
|---|---|---|
| 마크다운 문서와 보고서(회고, 분석, 시놉시스, 리뷰 등) | 세션 보드 폴더의 Soulstream 마크다운 문서 | `create/get/update_markdown_document`, `document_id` 참조 |
| 비-마크다운 파일(이미지, 바이너리, 데이터, 스크립트) | `./.local/artifacts/` 로컬 파일 | Write / Edit |
| `plan.json` (`create_plan.py` 입력) | `./.local/artifacts/plans/` 로컬 파일 | Write |

마크다운 문서는 문서 MCP를 쓸 수 없는 환경에서만 로컬 파일 fallback을 쓰고 산출 안내에 사유를 남긴다.

## 보드 마크다운 문서 (기본)

- **생성**: `mcp__soulstream__create_markdown_document(folder_id, title, body)` -> `document_id` 반환.
  - `folder_id`: 세션 컨텍스트 `board_workspace.folder_id`(추측 금지).
  - `title`: 내용 식별 제목(`{슬러그} {YYYYMMDD-HHMM}` 권장; `analysis-1`, `temp`, `test` 금지). 같은 주제는 새 문서를 남발하지 않고 기존 문서를 갱신한다.
- **참고**: `get_markdown_document(document_id)`로 본문과 `version` 조회(모르면 보드 폴더에서 제목 검색).
- **수정**: `get_markdown_document(document_id)`로 최신 `version`을 읽은 뒤 `update_markdown_document(document_id, body, expected_version=version)`으로만 갱신(버전 충돌 시 재조회 후 반영).

## 로컬 파일 아티팩트 (비-마크다운 / plan.json)

- 경로: `./.local/artifacts/` 이하(`plans/`는 `create_plan.py`용 작업 계획 JSON, 나머지는 이미지/데이터/바이너리; `analysis/`는 문서 MCP 불가 시 fallback 전용).
- 파일명: `{YYYYMMDD}-{HHMM}-{slug}.{ext}` (타임스탬프: `date +%Y%m%d-%H%M`, kebab-case).
- 워크플로우:
  - 참고: `./.local/artifacts/` Glob 탐색 -> Read -> 요약 전달
  - 생성: 카테고리 선택(없으면 생성) -> `./.local/artifacts/{category}/{YYYYMMDD}-{HHMM}-{slug}.{ext}` Write -> 경로 안내
  - 수정: Glob 탐색 -> Read -> Edit -> 결과 안내

## 참조

- `analysis-cache.md`: 분석 캐시(마크다운 문서) 저장 메커니즘과 fallback 규칙
