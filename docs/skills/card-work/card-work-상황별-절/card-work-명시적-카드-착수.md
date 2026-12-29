---
title: 'card-work: 명시적 카드 착수'
description: ''
tags:
- rule-split
source_path: 'skills/card-work/card-work 상황별 절/card-work: 명시적 카드 착수'
id: pub_2f72a395e118
category: skill
subcategory: common
updated_at: '2026-12-03T04:13:24.660Z'
---

# card-work: 명시적 카드 착수

`card-work` 본문([SKILL.md](../SKILL.md))의 「명시적 카드 착수」 절에서 옮긴 글이다. 「」 안 다른 절 이름은 `card-work` 본문의 절이다.

## 명시적 카드 착수

- 담당 세션은 실제 작업할 카드를 확인하고 정식 상태 변경 도구나 착수 도구로 `running`을 기록하며, 호출 성공 확인 후 반영으로 본다.
- 현재 상태가 `todo`, `queued`, `blocked`, `running`, `review`, `done`, `cancelled`이거나 보관 카드여도 수동 상태 기록은 절차상 막지 않는다(재착수 사유와 보고 비필수).
- 자동배정 실제 실행은 런타임 신원과 배정 소비 절차를 따르며, 그 승인을 수동 상태 기록에 요구하지 않는다. 실행 신원을 직접 만들지 않는다.
- 같은 요청 재전송 시 같은 `idempotency_key`를 쓰고, 동시 수정 충돌은 최신 카드 확인으로 해결한다.
- 직접 대화는 관련 카드만 선택하고 질문이나 잡담으로 상태를 바꾸지 않는다. 소속 세션은 담당에 결과를 전달한다.
- 작업 완료 시 항목에 결과와 `caveat`을 달고, 진행 중 턴 종료 시 상황판과 노트를 맞춘다. 상태 변경 자유와 실제 완료를 혼동하지 않는다.

