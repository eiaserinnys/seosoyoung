---
title: codex-specific
description: ''
tags:
- agent-rules
- common
- scoped
- context-bundle
- codex
source_path: rules-scoped/codex-specific
id: pub_ac059f585f29
category: rule
subcategory: scoped
updated_at: '2026-10-03T17:00:17.043Z'
---

코덱스 백엔드로 도는 세션에만 주입되는 규칙 모음. 컨텍스트 번들 `codex-backend`의 `applies_when.backend`로 주입하며, 세션의 실제 백엔드(모델 프리셋)로 판정하므로 어느 인격이든 코덱스로 돌면 실리고 클로드로 돌면 실리지 않는다.
