---
title: 'card-work: 끝내는 법과 확인 등급'
description: ''
tags:
- rule-split
source_path: 'skills/card-work/card-work 상황별 절/card-work: 끝내는 법과 확인 등급'
id: pub_d0af943d068a
category: skill
subcategory: common
updated_at: '2026-12-03T13:50:37.093Z'
---

# card-work: 끝내는 법과 확인 등급

`card-work` 본문([SKILL.md](../SKILL.md))의 「끝내는 법과 확인 등급」 절에서 옮긴 글이다. 「」 안 다른 절 이름은 `card-work` 본문의 절이다.

## 끝내는 법과 확인 등급

1. 끝내는 법(`close_when`)은 카드 생성 시 정하며 만든 뒤에는 바꾸지 않는다. `review`(기본)는 디렉터가 보고 닫고, `machine`은 모든 항목이 기계 통과면 담당이 검수 없이 닫는다. 디렉터가 발주 창에서 「기계 확인이 다 맞으면 바로 닫기」를 켜시거나 시험 통과 시 바로 닫으라 말씀하실 때만 `create_card`에 `close_when: "machine"`을 준다.
2. 확인 등급(`check`)은 항목마다 `set_card_items`, `add_card_item`, `report_card_item`에 준다.
   - `machine`: 봉인, 시험, 측정 명령이 0으로 끝나면 완료 판정이 되는 결과
   - `eye`: 화면, 그림, 문서처럼 눈으로 봐야 하는 결과
   - `taste`: 문구나 디자인 선택처럼 디렉터 취향으로 정하는 결과
   애매하면 비워 둔다. `close_when: "machine"` 카드는 모든 항목에 등급을 단다.
3. `machine` 항목을 끝낼 때는 `report_card_item(state: done)`의 `verdict`에 단위 폴더의 봉인 결과 JSON(`review-packet.json` 또는 `deploy-packet.json`)을 원문 그대로 넣는다.
   - 코드 동작이나 시험 판정 항목: `review-packet.json`(배포 봉인에는 볼 것 표시가 없으므로 동작 항목에 금지).
   - 배포 반영만 판정하는 항목: `deploy-packet.json`.
   - JSON을 고치거나 `marks`를 지우지 않는다. 캡처와 링크는 `evidence`에 따로 단다.
4. 서버는 `machine` 항목 완료, `verdict` 종료 코드 0, 기준본 해시 일치, 볼 것 표시 없음일 때만 기계 통과로 센다. 아니면 눈 확인으로 내리고 카드 상세에 판정 칩(미통과, 확인 미완료, 볼 것)을 붙인다.
5. `close_when: "machine"`이고 제외되지 않은 항목이 모두 기계 통과면 「검수를 요청하기 전에 남은 일을 정리한다」대로 정리한 뒤 `request_card_review` 대신 `set_card_status(status: done, report)`로 닫는다(디렉터 재오픈 가능).
6. 하나라도 미통과이거나 `eye`, `taste` 항목이 있으면 검수를 요청한다. 검수 대기 카드에는 봉인의 볼 것이 「볼 것」 줄로 붙는다. `close_when: "review"` 카드도 등급과 `verdict`를 달면 같은 화면이 나온다.
7. 기계로 닫힌 카드를 디렉터가 다시 여시거나 커멘트를 다시면 「들어온 카드에서 답한다」의 수정 지시 순서로 간다.

