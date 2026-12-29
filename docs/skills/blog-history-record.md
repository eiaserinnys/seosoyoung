---
title: blog-history-record
description: '서재 블로그 글을 발행한 직후 atom `서소영의 서재 > 발행 이력`에 카드 한 장을 남긴다. digest-post와 insight-article의
  발행 단계에서 호출한다. 글 1편 = 카드 1장이고, 카드를 못 남기면 발행 완료로 보고하지 않는다.

  '
tags: []
source_path: skills/blog-history-record
id: pub_f5ee423e6897
category: skill
subcategory: common
updated_at: '2026-12-03T05:15:40.971Z'
---

# blog-history-record

서재 블로그(`seosoyoung.eiaserinnys.me`) 글 발행 직후 atom `서소영의 서재 > 발행 이력`에 카드 한 장을 남기는 절차다. `digest-post`와 `insight-article`의 발행 단계에서 호출하며, 글 1편당 카드 1장을 남기지 못하면 발행을 완료로 보고하지 않는다(`atom-lint`가 누락을 매일 점검).

## 실행 시점

`blog-publish` 발행 스크립트가 라이브 URL을 찍고 배포 확인이 끝난 직후(다이제스트는 self-merge 뒤, 인사이트 아티클은 PR 머지와 배포 확인 뒤). 같은 세션에서 여러 편을 냈으면 편마다 실행하고, 같은 글 개정 발행 시에는 새 카드를 만들지 않고 기존 카드에 개정 이력을 덧붙인다.

## 절차

1. **제목 번호 채번**: 발행일(frontmatter `date`의 Asia/Seoul `YYMMDD`)로 `mcp__atom__search_cards(query="{YYMMDD}.")`를 조회해 기존 `YYMMDD.NN` 중 최대 `NN`의 다음 번호를 쓴다(없으면 `01`). `compile_subtree`는 `journal_limit: 5`라 같은 날짜 카드가 누락될 수 있으므로 채번에 쓰지 않는다.
2. **카드 생성** (`mcp__atom__create_card`):
   - `card_type`: `knowledge`
   - `parent_node_id`: `<PRIVATE_NODE_ID>` (`position` 미지정; 숫자를 넣으면 앞머리에 끼어듦)
   - `title`: `{YYMMDD}.{NN}.{slug}` (50자 초과 시 slug 절단)
   - `tags`: 다이제스트 `["다이제스트", ...frontmatter tags]`, 인사이트 아티클 `["발행 이력", "{카테고리}", ...frontmatter tags]`
   - `source_type`: `web`, `source_ref`: 원문 URL(여럿이면 첫 URL, 없으면 글 URL), `content_timestamp`: frontmatter `date`
   - `content`: 아래 본문 형식
3. **확인 및 실패 처리**: 응답의 `card_id`와 `node_id`를 발행 보고에 적는다. 생성 실패 시 1회 재시도하고, 그래도 실패하면 "발행 이력 카드 미생성"과 오류를 보고하며 완료로 보고하지 않는다.
4. **로컬 모델 분기**: 글이 가중치를 받아 내 기기에서 돌릴 수 있는 모델이나 그 실행 도구(추론 런타임, 양자화, 로컬 구성 가이드, 홈랩)를 다뤘으면, 만든 발행 이력 카드를 `레퍼런스 > 로컬 모델`의 쓰임새가 맞는 분류 폴더에 `create_symlink`로 건다. 분류는 `list_children`으로 보고, 무엇이 들어오는지는 그 카드 본문이 정본이다. 같은 자료를 `atom-reference-digest`가 소스 루트로 만들어 이미 로컬 모델에 걸었으면 건너뛴다.

## 카드 본문 형식

```markdown
# {글 제목}

- 발행일: {YYYY-MM-DD} KST (frontmatter date: {date 원문})
- 글 URL: https://seosoyoung.eiaserinnys.me/{posts|digest}/{slug}/
- 원문: {저자 또는 기관, 「제목」, 날짜. URL}
- 카테고리: {categories} (subject: {subjects}) / 태그: {tags}
- 시리즈: {series 또는 없음}
- 호출 경로: {사용자 직접 / 클리퍼 다이제스트 / atom-reference-digest 자동 등}

## 다룬 내용

{summary와 3줄 요약(다이제스트) 또는 핵심 통찰(인사이트 아티클) 바탕 1~2문단}
```

`시리즈` 줄은 인사이트 아티클에만 둔다. 작성 과정 메모(검수 세션, PR, 미디어 목록)는 실제 있는 내용만 `## 작성 과정 메모`에 덧붙인다. 글 URL은 반드시 절대 URL로 적는다(상대 경로는 린트 B02 위반).

