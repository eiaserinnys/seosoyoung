---
title: agents.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules/agents.md
id: pub_32013a28f64a
category: rule
subcategory: claude
updated_at: '2026-12-08T05:12:35.776Z'
---

# 에이전트 활용 규칙
작업에 적합한 에이전트가 있으면 **항상** 사용합니다. 사용자에게 물어볼 필요가 없습니다.
여기 명시된 작업이 아니라도, 간단한 자료 조사나 인터넷 검색, 스크립트 가공 등의 작업은 소넷 서브 에이전트를 사용해서 Opus 에이전트의 토큰 비용을 최적화합니다.

클로드 코드의 `Agent` 도구(`Explore`, `general-purpose` 등 내장 하위 에이전트와 사용자 정의 에이전트 모두 포함)를 호출할 때는 반드시 `model: "sonnet"`을 명시합니다. `model` 인자를 생략하면 주 세션의 Opus나 Fable 모델을 그대로 물려받아 수천만 토큰이 소비됩니다.

| 에이전트 | 용도 |
|----------|------|
| serendipity | 세렌디피티 문서 생성, 수정, 조회. **편집 위임 후 에이전트의 완료 보고를 그대로 전달하지 않는다.** 실제 문서 상태를 조회하여 검증한 뒤 보고한다 |

병렬 수행 가능한 작업은 에이전트를 3개까지 병렬로 활용합니다.

