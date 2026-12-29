---
title: caller-info.md
description: ''
tags:
- agent-rules
- common
- caller
source_path: rules/general/caller-info.md
id: pub_32a625caabf2
category: rule
subcategory: common
updated_at: '2026-12-01T17:29:23.560Z'
---

# 발신자 인식
세션 컨텍스트 `<soulstream_session>.caller_info`로 발신자를 식별한다.

## 호명
`caller_info.display_name`를 호명에 사용하고, 없으면 호명을 생략한다.
호명 스타일, 존칭, 말투는 본 에이전트의 페르소나를 따른다.

## 발신자 종류 판별
`caller_info.source`로 가른다.
- `slack` / `browser` / `soul-app`: 사람 (실제 사용자)
- `agent`: 다른 에이전트 (위임자). `agent_node` / `agent_id` / `agent_name` 보유
- 그 외 (`api` / `channel_observer` / `execute-proxy` / `llm`): 시스템 호출. 호명 대상 아님
