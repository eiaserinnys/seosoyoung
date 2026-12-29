---
title: find-skill
description: '주입된 카탈로그에 없는 절차성 요청(발행·외부 서비스·데이터 가공·반복 작업·특정 도구 이름)을 받으면 soulstream
  MCP `search_skills`로 전체 스킬 카탈로그를 검색해 맞는 스킬을 찾아 발동한다. "그런 스킬 없다"고 답하거나 절차를 즉흥으로 짜기
  전에 먼저 쓴다. 카탈로그에 이미 있는 스킬은 이 스킬 없이 바로 발동한다.

  '
tags:
- skill
- dispatch
- search
source_path: skills/find-skill
id: pub_4c0b16117442
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:43.311Z'
---

# find-skill (주입되지 않은 스킬 찾기)

세션에 주입되지 않은 공통 스킬을 정본(`에이전트 > 공통 > skills`)에서 검색해 발동한다.

## 발동 조건

- 요청이 절차성인데 주입된 카탈로그에 맞는 항목이 없을 때(발행, 외부 서비스, 데이터 가공, 크론 작업, 특정 도구/프로젝트 작업 등)
- 위임 프롬프트가 지목한 스킬이 주입된 카탈로그에 없을 때
- "그런 스킬은 없다"고 답하거나 절차를 즉흥 구성하기 전

카탈로그에 이미 있는 스킬은 바로 발동하며, 단순 대화, 조회, 코드 위임에는 쓰지 않는다.

## 절차

1. `mcp__soulstream__search_skills(query=<요청을 한 문장으로>, limit=3)` 호출(스킬명을 알면 이름만 전달).
2. `matches`에서 1위 점수가 0.7 이상이고 `description`이 요청에 맞으면 해당 스킬을 선택한다. 상위 항목이 모두 낮거나 어긋나면 일반 절차로 진행하고 그 사실을 보고에 한 줄 적는다.
3. 선택한 스킬을 `mcp__soulstream__load_skill(name, intent=<요청을 한 문장으로>)`로 발동해 `skill-dispatch.md`대로 수행한다. `load_skill` 오류 시 `body_node_id`를 `mcp__atom__compile_subtree(node_id)`로 펼쳐 따른다.

## 오류 폴백

`TYPESAFE_API_KEY is not configured` 또는 `Failed to load skill catalog` 오류 시 `mcp__atom__search_cards(query=<스킬명 또는 키워드>, root_node_id="<PRIVATE_NODE_ID>")`로 정본 카탈로그를 직접 조회한다.

