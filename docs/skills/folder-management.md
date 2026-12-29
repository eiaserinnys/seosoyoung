---
title: folder-management
description: 'PAS가 새 카드를 작업실에 맡기게 될 때 같은 종류의 일이 세 번째인지 보고, 맞으면 전용 폴더를 만들어 프로젝트 페이지에
  그 일의 안내와 atom 참조를 싣는 절차. 사용자가 폴더를 새로 만들라고 할 때도 맥락을 싣는 법으로 쓴다.

  '
tags:
- skill
- folder
- workflow
- skill-body
source_path: skills/folder-management
id: pub_f98166e1e526
category: skill
subcategory: common
updated_at: '2026-11-28T13:20:15.286Z'
---

# 폴더 관리

PAS가 같은 종류의 일이 작업실에 세 번째로 들어올 때 전용 폴더를 만들어 그 일의 맥락을 싣는 절차다. 작업실은 갈 곳이 정해지지 않은 일을 받는 일반 폴더다. 실제 폴더는 PAS 규칙에 적혀 있고, 클린 설치에서는 「작업실」이다. 폴더를 고르는 순서는 PAS 규칙의 「카드로 일을 맡긴다」가 정본이다.

## 전용 폴더를 만드는 때

새 카드의 목적지가 작업실로 정해지면(관련 카드가 작업실에 있어서 정해진 때도) 맡기기 전에 한 번 본다. `search_cards(query=<이 일의 낱말>, folder_id=<작업실>)` 한 번으로 같은 종류의 카드를 찾고, 둘이 모두 맞으면 만든다.

- 이번 일과 따로 들어온 요청이 이미 두 건 있다(이번이 세 번째). 한 요청의 조사, 구현, 재시도는 한 건이다.
- 세 건이 똑같이 시작할 때 필요한 안내를 한두 문장으로 쓸 수 있다. 정본 위치, 읽을 스킬, 산출물 목적지처럼 첫 행동을 바꾸는 것이다.

예약 작업이 만드는 카드(일일 회고, 일지)와 카드 없는 세션은 세지 않는다. 프로젝트 폴더 안의 되풀이는 대상이 아니다. 하위 폴더를 만들지 않는다.

## 만드는 법

`create_folder`를 부를 수 있는 세션은 직접 부른다. PAS는 이 도구가 막혀 있으니 카드 없이 작은 세션에 맡긴다: `create_agent_session(agent_id="seosoyoung-lite", model_preset="claude-sonnet", reasoning_effort="low", folder_id=<작업실>, notify_completion=true, prompt)`. `prompt`에는 「`create_folder`를 아래 인자 그대로 한 번 부르고, 결과 `folder`의 id 한 줄로 끝낸다. 다른 일은 하지 않는다.」와 인자 전체를 적는다.

```json
{"name": "🎬 서소영 숏츠", "idempotency_key": "folder-shorts",
 "initial_context": {"guidance": "<300자 안>",
  "atom_references": [{"instance": "atom", "node_id": "<노드 UUID>", "node_title": "<노드 제목>", "depth": 2, "titles_only": true}]}}
```

- `name`은 이모지 하나와 디렉터가 그 일을 부르는 말이다. `parent_folder_id`는 넣지 않는다. 최상위에 있어야 `list_child_folders` 한 번으로 다시 찾는다. `idempotency_key`는 빼면 거절된다. 다시 부를 때도 같은 값을 쓴다.
- `guidance`에는 이 폴더가 맡는 일 한 줄, 정본 위치(스킬, 리포 경로, atom 노드, 문서), 매번 지킬 것 한두 줄만 쓴다. 사실을 옮겨 적지 않고 가리킨다.
- 그 일의 atom 노드가 없으면 `"atom_references": []`로 둔다. 칸을 빼면 거절된다. 빈 노드를 새로 만들지 않는다.
- 폴더 프롬프트, 폴더 atom 노드, `session_defaults`는 쓰지 않는다.
- 작은 세션이 실패로 끝나면 이번 일은 작업실에 맡기고, 다음 같은 요청 때 다시 본다.

## 만든 뒤

- 이번 카드를 새 폴더에 맡긴다.
- 검색에서 나온 같은 종류 카드 가운데 끝난 것(done, cancelled)만 `move_card(card_id, folder_id)`로 옮긴다. 실행 중인 카드와 세션은 옮기지 않는다.
- 그 폴더 카드의 `brief`에는 `guidance`에 있는 것을 다시 쓰지 않는다.
- 디렉터께 묻지 않는다. 그 턴의 답에 한 줄로 알린다(「숏츠 일이 세 번째라 🎬 서소영 숏츠 폴더를 만들고 지난 카드 2장을 옮겼습니다」). 되돌리라 하시면 카드를 작업실로 되옮기고, 폴더 보관은 같은 방법으로 작은 세션에 맡긴다.
- 하지 않는다: 기존 폴더 재분류와 소급 이관, 폴더 정리 주기 작업, 점수나 카운터, 프로젝트 폴더 아래 하위 폴더, 세션 옮기기.

