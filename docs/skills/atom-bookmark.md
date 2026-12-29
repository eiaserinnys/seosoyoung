---
title: atom-bookmark
description: 'URL을 간략히 파악해 atom `레퍼런스 > 북마크` 하위에 카드 한 장으로 등록하는 빠른 북마크 스킬.

  "북마크해줘", URL과 함께 "기억해둠/저장해둠/나중에 볼게", 소화 의도 없는 URL 단독 전달 시 사용.

  Do NOT use for: 자료를 완전히 소화해 분해 저장(atom-reference-digest).

  '
tags: []
source_path: skills/atom-bookmark
id: pub_51b43256213b
category: skill
subcategory: common
updated_at: '2026-12-03T05:15:40.809Z'
---

# atom 북마크 스킬

URL의 핵심만 파악해 atom `레퍼런스 > 북마크` 아래에 `knowledge` 카드 1장으로 등록한다. 로컬에서 돌릴 수 있는 모델과 그 실행 도구는 `레퍼런스 > 로컬 모델` 아래에 등록한다(2단계 로컬 모델 분기). 자료를 여러 카드로 분해해 소화하는 `atom-reference-digest`와 구분된다.

## 절차

### 1단계: 사이트 파악

- 일반 웹페이지: `WebFetch(url, "제목, 목적, 주요 기능, 사용 시점을 파악")`
- WebFetch 실패 시: GitHub 리포 URL이면 `gh repo view {owner/repo}`로 조회하고, 그 외는 도메인과 경로에서 추론하되 내용 확인 실패 사실을 `content`에 명시한다.
- 목적, 주요 기능, 사용 시점을 1~3문장으로 구체적으로 요약한다(예: "Zod는 TypeScript 우선 스키마 검증 라이브러리. 외부 API 응답이나 폼 입력값을 검증할 때 사용").

### 2단계: 배치 위치 확인

**로컬 모델 분기**: 대상이 가중치를 받아 내 기기에서 돌릴 수 있는 모델이거나 그 실행 도구(추론 런타임, 양자화, 특정 모델용 ComfyUI 노드, 로컬 RAG, 로컬 모델이 핵심인 앱)면 북마크에 두지 않는다. `레퍼런스 > 로컬 모델`을 `list_children`으로 열어 쓰임새가 맞는 분류 폴더 아래에 둔다. 무엇이 들어오는지, 분류와 배치 기준은 그 카드 본문이 정본이다. 클라우드 API 전용 서비스, 프롬프트 모음, 리더보드는 아래 1~3을 따른다.

1. `mcp__atom__list_children(node_id="<PRIVATE_NODE_ID>")`로 레퍼런스 루트 하위를 조회해 제목에 "북마크" 또는 "bookmark"가 있는 노드를 찾는다.
2. 해당 노드 하위를 `list_children`으로 조회해 기존 `structure` 카테고리를 확인한다.
3. 주제가 맞는 기존 카테고리가 있으면 그 아래에, 없으면 북마크 루트 바로 아래에 배치한다. 새 카테고리는 만들지 않는다.

### 3단계: 카드 생성

`mcp__atom__create_card` 호출 필드:
- `card_type`: `"knowledge"`
- `title`: 사이트/서비스/라이브러리 이름(영문 또는 한글 병기)
- `source_ref`: 원본 URL(필수)
- `source_type`: `"web"`
- `content`: 목적, 주요 기능, 사용 시점 1~3문장. 로컬 모델이면 `로컬 모델` 카드의 「카드 본문에 적을 것」(원본 링크, 크기와 필요 메모리, 라이선스, 맥 실행, 파이프라인 후보)을 확인한 만큼 목록으로 덧붙인다.
- `tags`: 기술 스택, 카테고리, 용도 3~6개(로컬 모델이면 `로컬 모델` 포함)
- `parent_id`: 2단계에서 결정한 배치 위치 `node_id`

### 4단계: 완료 보고

```text
북마크 등록 완료.
- 카드: {카드 제목}
- 위치: 레퍼런스 > 북마크 > {카테고리명 또는 "바로 아래"} (로컬 모델이면 레퍼런스 > 로컬 모델 > {분류})
- 요약: {content 첫 문장}
```

## 클리핑 요청 완료 시 결과 회수 (클리퍼 MCP)

요청에 `clip_id`가 있는 클립 디스패치이면 카드 생성 후 `atom-reference-digest` 「클리핑 요청 완료 시 결과 회수」 규약대로 `update_clip_result`를 호출한다.

- `summary`: 등록한 북마크 핵심 1~3문장
- `result_url`: 3단계에서 만든 북마크 `knowledge` 카드 `node_id`를 `get_node`로 직전 검증한 `<ATOM_URL>/#<node_uuid>`

