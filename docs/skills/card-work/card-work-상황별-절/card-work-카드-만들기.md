---
title: 'card-work: 카드 만들기'
description: ''
tags:
- rule-split
source_path: 'skills/card-work/card-work 상황별 절/card-work: 카드 만들기'
id: pub_413e3e64c093
category: skill
subcategory: common
updated_at: '2026-12-22T02:29:05.453Z'
---

# card-work: 카드 만들기

`card-work` 본문([SKILL.md](../SKILL.md))의 「카드 만들기」 절에서 옮긴 글이다. 「」 안 다른 절 이름은 `card-work` 본문의 절이다.

## 카드 만들기

- 메인 화면 입력창은 세션 시작이지 카드 작성이 아니다. 카드는 「+ 카드」로 저장하거나, 미담당 세션이 `create_card(folder_id, title, request, assignee={kind: session, session_id: 본 세션})`로 만들어 맡는다. 이미 담당 중이면 「한 세션 한 카드, A/S와 새 업무」를 따른다.
- 사용자가 준 그림이나 파일이 일에 필요하면 `create_card`(PAS는 `dispatch_work`)의 `attachments`로 카드에 붙인다. 카드 첨부는 담당 세션과 `card_id`로 띄운 작업 세션이 첫 턴에 받으므로 `brief`와 위임 글에 로컬 경로를 적지 않는다(상자 안 세션은 다른 세션의 `incoming`을 읽지 못한다). 이미 도는 작업 세션에 새 첨부를 넘길 때는 `attachment_id`를 적어 `resolve_attachment`로 읽게 한다.
- 새 폴더는 사용자 명시 요청 시에만 `folder-management`의 「만드는 법」대로 만들고, 카드는 현재 세션 폴더(`<soulstream_session>.folder`)에 만들되 다른 폴더 일일 때만 `folder_id`를 지정한다. 되풀이 일 전용 폴더는 PAS가 만든다.
- `create_card`(기본 드래프트)로 만들고 `run_card(card_id)`로 드래프트, 대기, 보류 카드를 실행한다(설정된 노드, 에이전트, 모델로 새 담당 세션 생성 또는 기존 담당 깨우기, 비담당 카드도 실행 가능; 즉시 실행은 `create_card(run=true)`).
- 실행 세션은 부른 세션의 자식이 아니므로 자동 완료 보고가 돌아오지 않고 경과는 카드에서 본다. 다른 카드를 시작하려고 `create_agent_session` 후 `transfer_card_assignee`로 잇지 않는다.
- 급하지 않은 일은 `queue=true`로 대기에 올린다(PAS가 노드 상황을 보고 꺼냄, `queue-management.md`). `run`과 `queue`는 함께 쓰지 않는다. 실행 시작 확인이 `pending`이면 잠시 뒤 `run_card`로 재확인한다.
- 선행 카드가 끝나야 시작할 카드는 `create_card`에 `depends_on`(선행 `#번호`나 UUID, 10장까지)과 `queue=true`를 함께 준다(`run=true` 불가, 순서를 제목에 적지 않음). `depends_on`은 실제 미완성 선행 산출물이 필요할 때만 두고 유지한다. 선행 카드의 핵심 기반이나 인터페이스 PR이 `main`에 머지되어 후속 카드의 독립 단위(물리, 백엔드, 별도 모듈 등)가 파일 충돌 없이 착수 가능하면, 선행 카드의 최종 마무리와 검수 완료를 기다리지 않고 `update_unstarted_card(depends_on)`로 선행 의존을 해제하거나 조정해 병렬 착수한다(인계에 선행 카드 진행 중 PR의 수정 파일과 충돌 회피 경계를 함께 적는다). 미시작 카드는 `update_unstarted_card(depends_on)`(빈 배열은 전체 삭제), 시작 카드는 담당이 `set_card_depends_on`으로 수정한다. 선행이 모두 끝나면 `[선행 카드 완료]` 메시지가 온다. `list_cards`와 `get_card`의 `dependsOn` 항목은 `{id, number, title, status, archived, met}`이며, `met`은 선행 완료(설정 「검수 대기도 끝난 것으로 친다」 켜짐 시 검수 대기 포함)일 때 참이다. 모두 `met`이 되기 전에는 대기가 꺼내지 않으며, 설정 「풀린 카드를 바로 시작한다」 켜짐 및 중앙 배정 꺼짐 시 실행 상한 무관하게 즉시 시작한다. `run_card`는 선행을 무시하고 시작한다. 시작 프롬프트에 「선행 카드: #12 제목(완료)」가 실리면 `get_card`로 선행 결과를 읽는다. 선행이 취소되거나 완료 전 보관되면 대기에 남아 「선행 취소됨 #12」나 「선행 보관됨 #12」로 표시되므로, 사용자에게 선행 변경, 제거, 카드 취소 중 선택을 묻는다.

