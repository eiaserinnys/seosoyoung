---
title: review-spec
description: 'Soulstream 업무 항목의 작업 명세를 Codex 환경에서 검토한다. "명세/스펙 리뷰", "항목 검토해줘" 요청 시
  사용한다.

  '
tags:
- skill
- common-skill
- review-spec
- skill-body
source_path: skills/review-spec
id: pub_78067d248531
category: skill
subcategory: common
updated_at: '2026-10-05T23:04:21.353Z'
---

# review-spec

Soulstream 카드의 작업 명세를 가져와 실행 가능성, 완결성, 설계 품질을 검토한다.

## 명세 정본

사용자 요청과 현재 경과는 Soulstream 카드의 `request`와 `brief`, 확정된 추가 커멘트에서 읽는다. 상세 설계와 검증 계획은 위임 프롬프트 또는 카드가 연결한 분석 캐시에서 읽는다. 카드 필드와 기록 방식은 공통 `card-work` 스킬이 정본이며, `brief`에 설계 전문과 체크리스트를 요구하지 않는다.

- 사용자나 위임 프롬프트가 `card_id`를 지정하면 그 카드를 정본으로 삼는다.
- 지정이 없으면 현재 세션 컨텍스트의 `card`를 대상으로 한다. 카드가 없으면 위임 프롬프트의 설계 절을 명세로 본다.

## 절차

1. `get_card(card_id)`로 `request`, `brief` 전체, 이전 보고와 질문 및 커멘트를 가져오고 연결된 설계 명세를 읽는다. 같은 폴더의 선후 카드 맥락이 필요하면 `list_cards(folder_id)`로 함께 읽는다.
2. 카드가 선행 카드의 산출물에 의존하거나 머지, 정리 카드이면 선행 산출물 미존재는 결함이 아님을 리뷰 프롬프트에 명시한다.
3. 명료성, 실행 가능성, 완결성, 설계 품질, UX 영향을 실제 코드와 경로에 대조한다.
4. 사용자가 별도 sub-agent 리뷰를 명시한 경우에만 읽기 전용 검증으로 위임한다.
5. 경미한 수정 후 승인 지적만 있거나 리뷰 5회를 넘으면 추가 리뷰 대신 통과 또는 재작성 판단을 한다.

## 주의

- `request`와 `brief` 전문을 축약하지 않는다.
- 리뷰 중 카드나 코드를 먼저 수정하지 않는다.
- 배포, 재시작, `agents.yaml` 수정은 범위가 아니다.

