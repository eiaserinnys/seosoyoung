---
title: no-anthropic-api-key.md
description: ''
tags:
- agent-rules
- writer-seosoyoung
- claude
source_path: rules/general/no-anthropic-api-key.md
id: pub_492d81cda978
category: rule
subcategory: common
updated_at: '2026-12-01T17:29:23.820Z'
---

# ANTHROPIC_API_KEY 사용 금지

`ANTHROPIC_API_KEY`를 어떤 서비스에서도 정의하거나 사용하지 않는다.
Soulstream/Claude Code는 계정 인증(OAuth)을 사용하며, 이 키가 존재하면 API 과금으로 전환되어 비용이 발생한다.

Anthropic 모델이 필요한 부가 기능은 기능별 전용 키 사용: `RECALL_API_KEY`, `TRANSLATE_API_KEY`, `{기능명}_API_KEY`
