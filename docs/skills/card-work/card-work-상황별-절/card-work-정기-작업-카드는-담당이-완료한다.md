---
title: 'card-work: 정기 작업 카드는 담당이 완료한다'
description: ''
tags:
- rule-split
source_path: 'skills/card-work/card-work 상황별 절/card-work: 정기 작업 카드는 담당이 완료한다'
id: pub_7de5ec436c92
category: skill
subcategory: common
updated_at: '2026-12-03T04:13:24.603Z'
---

# card-work: 정기 작업 카드는 담당이 완료한다

`card-work` 본문([SKILL.md](../SKILL.md))의 「정기 작업 카드는 담당이 완료한다」 절에서 옮긴 글이다. 「」 안 다른 절 이름은 `card-work` 본문의 절이다.

## 정기 작업 카드는 담당이 완료한다

- 대상: 반복 예약 세션이 만든 카드(일일 작업 회고, 일지와 사용자 프로필, 아침 TODO 준비와 알림 등 예약 프롬프트가 이 절을 가리키는 카드)와 클리퍼 클립 디스패치(요청에 `clip_id`)로 받은 다이제스트 카드.
- 일을 마치면 항목에 결과, 증거, 못 본 것을 단 뒤 `request_card_review` 대신 `set_card_status(status: done, report)`로 스스로 완료한다(검수 대기 금지).
- 디렉터 판단이나 제안이 필요할 때만 `ask_card_question`으로 묻는다(여러 제안은 선택지 있는 한 질문에 묶음). 답 반영 후 완료한다.
- 실패나 중단으로 결과를 못 냈으면 완료하지 않고 막힘으로 두고 까닭을 노트에 쓴다.

