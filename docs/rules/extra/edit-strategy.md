---
title: edit-strategy.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules-extra/edit-strategy.md
id: pub_6671afd28142
category: rule
subcategory: extra
updated_at: '2026-12-01T17:30:41.552Z'
---

# 대량 패턴 변환 전략

같은 코드 패턴이 5곳 이상(N≥5) 등장하면 단건 Edit을 N회 반복하지 않는다. 긴 atom 카드나 여러 atom 카드 일괄 편집은 `atom-card-edit` 스킬을 따른다.

## Read-then-sweep 절차

1. **큰 영역 1회 Read**: 영향 영역을 한 번에 읽어 변환 맥락을 확보한다.
2. **패턴 분류**: 변환 패턴별로 묶는다(예: `X.children.some(...)`, `X.children.length`).
3. **그룹별 Edit**: 고유한 앞뒤 문맥 1쌍으로 묶어 처리한다.
4. **`replace_all=true` 활용**: 패턴이 완전히 동일하고 다른 문맥과 충돌하지 않으면 1회 Edit으로 일괄 변환한다.

## sed 사용 조건

`sed -i`는 아래 세 조건을 모두 충족할 때만 사용한다.

- 동일 패턴 30곳 이상(N≥30)
- 완전 자동화 가능한 변환(예: import 경로)
- 변환 후 기계 검증 가능(타입 검사, lint, grep 0건)

사용 직후 `git diff`로 정합을 확인한다.

