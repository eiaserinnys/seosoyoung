---
title: rules-scoped
description: ''
tags:
- agent-rules
- common
- scoped
- context-bundle
source_path: rules-scoped
id: pub_5d3f5a182424
category: rule
subcategory: scoped
updated_at: '2026-10-03T17:00:26.652Z'
---

노드, OS, 백엔드 조건부 규칙 보관소. 프로필 atom_contexts에 직접 올리지 않고, 중앙 컨텍스트 번들(`/api/context-bundles`)의 `applies_when`(node_id, os, backend 등)으로만 주입한다. 조건에 맞지 않는 세션에는 실리지 않는다(context_manifest status: filtered).
