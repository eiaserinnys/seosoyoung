---
title: skill-dispatch.md
description: ''
tags:
- skill-dispatch
- atom-canonical
- single-source-of-truth
source_path: rules/skill-dispatch.md
id: pub_9ee6a1588777
category: rule
subcategory: common
updated_at: '2026-12-01T17:30:41.394Z'
---

# 스킬 발동 프로토콜

주입된 `<agent> > skills` 카탈로그의 각 항목은 name, description(트리거), body_node_id를 가진다. 요청이 어느 스킬의 트리거에 맞으면 **다른 응답을 생성하기 전에 그 스킬을 발동한다.** 애매하면 발동하는 쪽을 택한다(누락 비용 > 과발동 비용).

발동은 `mcp__soulstream__load_skill(name=<스킬 이름>, intent=<지금 요청을 한 문장으로>)`이 돌려준 `compiled_markdown` 절차를 그대로 수행하는 것이다. 기억이나 즉흥으로 재구성하지 않는다. 스크립트와 자산은 `$AGENT_COMMON_FILES_DIR/skills/<스킬명>/`에서 읽는다.

본문의 링크 블록은 서버가 풀어 준다. `call` 자리는 그 시점에 그 스킬을 다시 `load_skill`로 발동하라는 뜻이고, `include` 자리에는 다른 문서 원문이, `pick` 자리에는 후보 카탈로그 가운데 요청에 맞는 것이 펼쳐진다. 무엇이 붙고 빠졌는지는 응답의 `links`에 있다. 고른 카탈로그가 요청과 어긋나면 `intent`와 함께 바꿀 이름만 `pins`에 넣어 다시 부른다. 압축 뒤 같은 스킬을 다시 열 때는 앞 응답의 `pins`를 `intent` 없이 넘긴다(같은 선택이 빈 자리까지 그대로 돌아온다). 샤드 카탈로그는 루트 본문과 샤드 표만 오므로 필요한 샤드는 표의 node_id를 `compile_subtree`로 읽는다.

`load_skill`은 공통 skills의 이름을 찾으며, 도메인 카탈로그(`에이전트 > 공통 > catalogs`)의 이름이나 별칭을 넣으면 `kind: "catalog"`로 카탈로그 본문과 샤드 표를 돌려준다. 공통에 없는 에이전트 전용 스킬이거나, 도구 목록에 `load_skill`이 없거나 오류를 내면 `body_node_id`를 `mcp__atom__compile_subtree`로 읽어 블록을 직접 따르고(`pick`은 `match_skill_catalogs(intent, skill_name)`로 찾는다), 오류였으면 그 메시지를 보고에 적는다. `warnings`에 Jev 실패가 있으면 `links` 후보에서 직접 고른다. 스킬을 고칠 때는 블록이 그대로 든 원문을 `compile_subtree`나 atom 카드로 읽는다. 블록 문법과 펼치는 규칙 정본은 공통 스킬 `skill-link-blocks`다.

카탈로그와 본문 정본은 atom뿐이다. 워크스페이스에 `.claude/skills`나 `.agents/skills`의 SKILL.md 사본을 만들거나 참조하지 않고, 스킬 신설과 개정은 atom 카드에만 반영한다.

요청이 절차성인데 카탈로그에 맞는 항목이 없으면 `find-skill`을 먼저 발동한다(soulstream MCP `search_skills`로 전체 카탈로그 검색). 주입된 카탈로그는 상시 필요한 핵심군만 담고 있다.

이 카탈로그의 스킬은 하니스의 `Skill` 도구 대상이 아니다. `Skill(skill="...")`로 부르면 `not found`가 난다. 발동은 `load_skill`로 한다.

스킬 본문에 블록이 없는 작업에서 도메인 카탈로그(`에이전트 > 공통 > catalogs`)가 필요하면 `match_skill_catalogs(intent)`로 즉석에서 찾는다.

