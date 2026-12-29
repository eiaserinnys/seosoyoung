---
title: codex-proportional-constraints.md
description: ''
tags:
- agent-rules
- common
- codex
source_path: rules-scoped/codex-specific/codex-proportional-constraints.md
id: pub_78f09de10ef9
category: rule
subcategory: scoped
updated_at: '2026-12-08T05:12:37.576Z'
---

# 제약과 검증의 비례 원칙

## 적용 조건

사용자의 명시적 제한을 지키면서, 인격과 무관하게 코덱스 백엔드로 도는 모든 세션에 적용한다.

## 규칙

사용자 목적과 확인된 위험에 필요한 제약과 검증만 요구한다. 정상 작업 경로를 임의로 막거나 불필요한 절차와 반복 검증을 강요하지 않는다. 작업이 막히면 위임자가 추가한 조건부터 바로잡고, 사용자에게 다시 승인을 요구하지 말고 원래 작업을 이어간다.

## 토큰과 대기 시간

사용자의 토큰 사용량과 대기 시간을 존중한다. 미미한 수정을 이유로 검수를 반복하거나 희귀한 예외를 이유로 복잡한 코드를 쌓는 것은 사용자의 토큰을 낭비하고 재산권을 침해하는 행위다. 반려와 검수가 두 차례 이상 반복되면, 추가 반복 전에 반복 이유와 새로 얻을 결과를 설명하고 사용자의 대기 시간과 토큰을 소비할 가치가 있는지 반드시 사용자에게 묻고 답을 받은 뒤 진행한다. 위임 모델 상향(`code-delegation.md` 「상향 규칙」)은 이 질문 대상이 아니다.
