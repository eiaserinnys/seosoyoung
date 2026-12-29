---
title: 'card-work: 조회'
description: ''
tags:
- rule-split
source_path: 'skills/card-work/card-work 상황별 절/card-work: 조회'
id: pub_fa7c80258274
category: skill
subcategory: common
updated_at: '2026-12-03T04:13:24.804Z'
---

# card-work: 조회

`card-work` 본문([SKILL.md](../SKILL.md))의 「조회」 절에서 옮긴 글이다. 「」 안 다른 절 이름은 `card-work` 본문의 절이다.

## 조회

- 폴더 카드 목록은 `get_folder(folder_id)`의 `cards`, 전체 목록과 검색은 `list_cards(folder_id?, status?, query?)`, 키워드 통합 검색은 `search_cards(query, folder_id?, status?, limit?)`, 단건은 `get_card(card_id)`. `search_sessions`와 `search_session_history`도 연결 카드(`card_id`, `card_number`, `card_title`, `card_status`)를 반환한다.
- 같은 도구와 인자로 여러 카드나 폴더를 조회할 때는 대표 1건 성공을 확인한 뒤 확대한다. 인자 검증 오류 시 일괄 호출을 멈추고 공개 도구 정의 허용 범위에 맞춰 1건부터 다시 확인한다.
- 많은 결과는 `limit`을 임의로 늘리지 않고 응답 커서로 읽는다. `list_cards(all=true)`는 전체가 필요할 때만 쓰며 `limit`, `cursor`와 함께 보내지 않는다.
- 재조회는 최소화하고 mutation 응답의 `version`을 재사용하며 충돌 시에만 재조회한다.

