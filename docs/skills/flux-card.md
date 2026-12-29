---
title: flux-card
description: 'Soulstream 업무 보드에 sandboxed HTML custom_view 카드를 생성·갱신한다. "Flux 카드 만들어",
  "업무 보드에 HTML 카드" 요청과 report-work-progress·html-make 결과를 보드에 붙일 때 사용. world state
  발행은 flux-publish.

  '
tags:
- skill
- common-skill
- flux-card
- skill-body
source_path: skills/flux-card
id: pub_8e596ffac017
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:52.169Z'
---

# Flux 카드 생성

Flux 카드는 Soulstream 업무 보드에 붙는 sandboxed HTML `custom_view`다. 대상 결정, 중복 방지, 생성과 갱신, 최종 검증을 한 경로로 처리한다.

## 경계

- **대상**: Soulstream 업무 폴더(`checklist_enabled=true`)의 HTML `custom_view` (체크리스트가 꺼진 폴더는 사용자가 폴더 보드를 명시한 경우만 허용).
- **비대상**: Flux 서비스의 workspace state/typed patch/Pages snapshot 발행(`flux-publish`), 앱스토어 앱/카드.
- HTML 제작이 필요하면 먼저 `html-make`를 사용한다(디자인 시스템 중복 정의 금지).

## 1. 대상 폴더 확정

1. 사용자가 `folder_id`를 지정했으면 그대로 사용, 없으면 `<soulstream_session>.folder`를 읽는다.
2. 현재 폴더의 `checklist_enabled`가 true면 정본으로 사용하고, false면 사용자가 폴더 보드를 명시한 경우에만 사용한다.
3. 대상을 확정할 수 없으면 폴더나 업무를 새로 만들거나 추측하지 말고 대상 업무를 요청한다. 다른 시스템으로 우회 게시하지 않는다.

## 2. HTML과 공개 에셋 점검

- 완결된 HTML 문자열이어야 하며 토큰, 자격증명, 개인정보, 비공개 사내 화면을 넣지 않는다.
- 이미지는 공개 가능한 R2 URL만 사용한다(로컬 절대경로, `file:`, `data:`, 인증 필요 임시 URL 금지).
- 사용자가 명시하지 않으면 별도 Pages 문서를 만들지 않는다.

## 3. 기존 카드 식별

1. `mcp__soulstream__list_custom_views(folder_id)`로 같은 폴더 카드를 조회한다.
2. `custom_view_id` 지정 시 그 카드를 갱신하고, 없으면 같은 논리 작업의 안정적인 제목이나 slug와 정확히 일치하는 카드만 재사용한다(논리 작업당 Flux 카드 1개 정본).
3. 후보가 여럿이면 임의로 덮어쓰지 말고 대상을 확인한다.

## 4. 생성

기존 카드가 없으면 `mcp__soulstream__create_custom_view`를 호출한다:
- `folder_id`, `title`, `html`, `caller_session_id`(caller 헤더 미전송 환경에서 현재 `agent_session_id`)
- `idempotency_key`: `flux-card:create:{folder-id}:{logical-slug}` (세션 ID 포함 금지)

## 5. 갱신

1. `mcp__soulstream__get_custom_view(custom_view_id)`로 최신 HTML과 revision을 읽는다.
2. `mcp__soulstream__patch_custom_view`에 `expected_revision`과 교체할 전체 HTML을 전달한다(`idempotency_key`: `flux-card:patch:{custom-view-id}:{expected-revision}`).
3. revision 충돌 시 최신 값을 다시 읽어 1회만 재시도하고, 두 번째도 충돌하면 덮어쓰지 말고 보고한다.

## 6. 완료 검증

성공 보고 전에 아래를 모두 확인한다:
- `mcp__soulstream__get_custom_view`로 최종 HTML과 revision 재조회 성공
- `mcp__soulstream__list_custom_views(folder_id)`에 같은 카드가 정확히 1회 노출
- 폴더, `title`, HTML이 요청과 일치하고 로컬 경로, `data:` URL, 깨진 공개 에셋 참조 없음

## 보고 형식

생성/갱신 여부, 카드 제목과 `board_item_id`/`custom_view_id`, 대상 폴더, 최종 revision, HTML 및 에셋 검증 결과를 간결하게 보고한다(실패 시 실패 지점과 완료 부분을 구분).

