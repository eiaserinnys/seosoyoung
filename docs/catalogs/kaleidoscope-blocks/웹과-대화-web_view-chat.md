---
title: '웹과 대화: web_view, chat'
description: ''
tags:
- catalog-shard
- kaleidoscope-blocks
source_path: 'catalogs/kaleidoscope-blocks/CATALOG.md/웹과 대화: web_view, chat'
id: pub_f5aca74f7cce
category: catalog
subcategory: common
updated_at: '2026-11-19T16:33:43.614Z'
---

# kaleidoscope-blocks: 웹과 대화 (web_view, chat)

웹 페이지를 띄우거나 작업 대화 제공자, 기기 로컬 에이전트, 앱 client 채널과 대화하는 블록이다. 쉘이 대부분을 맡아 앱 정의에 적을 것이 적다.

## web_view (3판)

웹 페이지 하나를 띄우는 웹 화면. 위에 뒤로, 앞으로, 새로고침 단추와 제목 줄(또는 주소창)이 있다. `requires.modules`에 `web: 1`이 있어야 하고, 앱 정의에 하나까지 둘 수 있다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `url` | `{ "state": 키 }` 또는 주소 글 | 열 주소. 정의에 적는 주소는 `http://`나 `https://`로 시작한다 |
| `on_navigate` | `{ "set_state": 키 }`(선택) | 페이지가 다른 주소로 가면 그 주소를 쓴다. 다시 열거나 다른 PC에서 열어도 보던 곳에서 이어진다 |
| `address_bar` | 참거짓(기본 거짓) | 주소창을 보인다. 거짓이면 제목만(정해진 사이트를 띄우는 앱) |

- 처음 열 때 `url`을 열고, 그 뒤 `url`의 값이 바뀌어 지금 페이지와 다르면 그 주소로 간다. 다른 블록(목록 등)에서 상태를 바꿔 페이지를 옮길 수 있다.
- 웹 화면은 쉘 화면 위에 따로 뜨는 창이라, 메뉴나 다른 창이 겹치면 그동안 정지 화면으로 바뀐다. 웹 화면 위에 다른 블록을 겹쳐 그릴 수 없다.
- `http`와 `https`만 열고, 페이지는 쉘의 코어 명령에 닿지 않는다. 새 창을 여는 링크도 같은 웹 화면에서 연다.
- 개발용 쉘(로컬 시험 쉘 포함)은 웹 화면을 띄우지 못하고 그렇다는 빈 상태를 보인다. 웹 화면은 디렉터 PC(Windows 설치본)에서만 보인다.

```json
{ "type": "web_view", "url": { "state": "url" }, "on_navigate": { "set_state": "url" }, "address_bar": true }
```

주소창이 있는 웹 브라우저는 기본 앱 `web-browser`로 이미 있다. 새 앱은 정해진 사이트를 띄울 때만 만든다.

정해진 사이트를 띄우는 앱(상태 기본값 `"url": "https://example.com/"`):

```json
{ "type": "web_view", "url": { "state": "url" }, "on_navigate": { "set_state": "url" } }
```

## chat (2판 대화 제공자 / 8판 로컬 에이전트 / 18판 client 채널 / 38판 loading, 별칭 agent_chat과 agent_session)

채팅 블록이다. 필드 없이 `{ "type": "chat" }`로 쓰면 앱 정의의 `agent` 대화 제공자(작업 PAS 등)와 대화하고, `permission`, `root`, `agents`, `selected`, `on_select` 다섯 필드를 모두 주면 이 PC의 로컬 코딩 에이전트(ACP)와 대화한다.

### 1. 제공자 대화 모드 (필드 없음, 2판, 대화 제공자 선언은 6판)

이 창이 있는 작업(워크스페이스)의 대화 제공자(`agent`)와 나누는 채팅이다. 블록에는 필드가 없고, 같은 작업의 대화 창은 모두 같은 대화를 본다. `requires.modules`에 `agent`가 있어야 한다.

- 창 위쪽에 프로필과 모델 고르기 줄이 있다. 모델은 제공자가 알려 준 실행 위치(노드)별로 묶이고, 쓸 수 없는 모델도 이유와 풀리는 때와 함께 보인다. 대화가 없으면 그 줄 바로 아래 「시작」이 있고, 있으면 대화 기록과 입력창(Enter 보내기, Shift+Enter 줄바꿈, 첨부 단추와 이미지 붙여넣기)을 보인다. 같이 보기를 켠 창의 글은 쉘이 대화 상대에게만 덧붙이고 기록에는 디렉터의 말만 남는다.
- 대화가 없을 때 시작 판에서 새 대화를 시작하거나, 제공자에 이미 있는 대화(다른 PAS 등)를 골라 연결한다(모듈 `agent` 4판, 쉘 v0.6.85). 창 머리는 대화 막대(대화 제목과 「대화 바꾸기」 아이콘)이고, 자기 대화일 때만 그 아래에 프로필, 실행 위치, 모델 고르기 막대가 붙는다. 연결한 대화는 이 작업의 것이 아니라 이름, 프로필, 모델, 지속 지시를 바꾸지 않는다. 「대화 바꾸기」로 연결을 풀거나 자기 대화를 놓고 시작 판으로 돌아간다.
- 대화 제공자는 앱 정의의 `agent`(블록 세트 6판)로 선언한다. 쉘이 제공자에 기기 로그인으로 직접 붙고, 서버 .env에는 아무것도 두지 않는다.

| `agent` 필드 | 값 | 뜻 |
|---|---|---|
| `protocol` | `"conversation-v1"` | 대화 제공자 규약 |
| `permission` | `connection` 권한 id | 제공자에 붙을 연결. 연결은 `set_connection`으로 등록한 `oauth`이고, 로그인 전이면 창이 로그인 단추를 보인다 |
| `base_path` | 상대 경로 글 | 연결 주소 아래 규약 경로 |
| `namespace`, `profile` | 바인딩 | 대화를 묶는 이름 공간(보통 `$storage_meta.bucket_id`)과 제공자가 쓰는 프로필 |
| `collection` | 바인딩(선택, 모듈 `agent` 5판) | 대화 모음. 저장소 항목 하나를 읽는 식(`{ "expr": "$storage.collection" }`)이어야 한다. 새 대화를 만들 때 이 값을 보내고, 이 항목의 저장값이 바뀌면 그 값과 다른 모음에 있는 기존 대화를 옮긴다. 값이 null이거나 비어 있으면 서버 기본 모음을 쓴다. 아래 「5. 대화 모음」 참조 |
| `model_order`, `selected_model` | 바인딩 | 모델 순서(모든 대화의 대체 순서)와 새 대화의 처음 모델 |
| `title_template` | 바인딩 | 대화 제목. `{workspace.name}`이 작업 이름으로 바뀐다 |
| `initial_instruction_template`, `instructions_template` | 바인딩 | 처음 지시(기록에 보이지 않음)와 지속 지시 |
| `attached_instructions_template` | 바인딩(선택, 모듈 `agent` 4판) | 연결한 대화에 말마다 덧붙이는 글. 연결한 대화의 지속 지시는 바꾸지 않으므로 작업 맥락(workspace_id 등)은 이 글로 전한다. `{workspace.id}`, `{workspace.name}`이 바뀐다 |
| `thread_entry` | 저장소 항목 id | 작업마다 대화 연결을 적는 json 항목. 키에 `{workspace_id}`, `presentation: "hidden"`. 연결하면 `attached: true`가 적히므로 schema에 `"attached": {"type": "boolean"}`을 둔다 |

```json
{ "type": "chat" }
```

### 2. 기기 로컬 에이전트 세션 모드 (8판, 모듈 local_agent 1)

창 하나가 이 PC에서 도는 코딩 에이전트 세션 하나다. 쉘 코어가 ACP(Agent Client Protocol)로 에이전트 CLI를 띄우고, 창 위쪽에서 에이전트, 작업 폴더, 에이전트가 알려 주는 설정(모델, 모드, 추론)을 고른다. 에이전트의 도구 승인 요청은 기록 끝에 선택지 단추로 뜬다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `permission` | `local_agent` 권한 id | 에이전트 실행 권한(`{ "module": "local_agent", "id": "run", "label": "에이전트 실행" }`) |
| `root` | `{ "permission": 권한 id }` | 에이전트의 작업 폴더(`files` 권한, `access: readwrite`, 폴더 범위) |
| `agents` | 바인딩 | 실행 명세 배열 `{ id, name, command, args, env, auth_methods? }`. 보통 `{ "expr": "$storage.agents" }` |
| `selected` | `{ "state": 키 }` | 고른 에이전트 id. null이면 고르기 전 |
| `on_select` | `{ "set_state": 키 }` | `selected`와 같은 키 |

- 앱마다 하나까지. `requires`는 `blocks` 8, `modules`에 `local_agent: 1`, `files: 1`(저장소를 쓰면 `storage: 1`).
- 기본 앱 `agent`(「에이전트」)가 쉘과 함께 나간다(리포 `apps/agent.json`). 에이전트를 더하거나 바꾸려면 MCP `write_app_storage(app_id: "agent", entry_id: "agents")`로 목록을 고친다.

```json
{ "type": "chat", "permission": "run", "root": { "permission": "work" }, "agents": { "expr": "$storage.agents" }, "selected": { "state": "agent_id" }, "on_select": { "set_state": "agent_id" } }
```


### 3. 클라이언트 채널 모드 (18판, client 4)

`client`를 주면 `chat` 블록은 앱 client가 해당 채널에 게시한 기록과 스트리밍 응답을 보이고, 사용자의 보내기, 취소, 첨부 열기 동작을 선언한 client action으로 전달한다. `client`는 `{ "channel", "on_send", "on_cancel", "on_attachment" }`를 가지며 각 action 이름은 앱 정의 `client.actions`에 있어야 한다. 앱 정의 `client.channels`에는 이 채널 이름을 둔다.

```json
{ "type": "chat", "client": { "channel": "thread", "on_send": "send", "on_cancel": "cancel", "on_attachment": "attachment" } }
```

`footer`는 기록과 입력 사이에 그릴 블록이다. 앱 client 출력에 연결할 수 있다.

```json
{ "type": "chat", "footer": { "type": "text", "value": { "client": "status" }, "style": "body" } }
```

격리 프레임은 `window.kaleidoscope.chat.publish(channel, envelope)`로 채널에 내용을 보낸다. 선언한 `client.channels`에 없는 이름이면 `false`를 돌려준다. envelope 종류는 `snapshot`(items, stream_id, text, busy, tool, queued), `event`(ConversationEvent), `attachment`(request_id, mime, bytes), `error`(CoreError)다. ConversationEvent 종류는 `snapshot`, `item`, `text`, `activity`다. 첨부 bytes는 ArrayBuffer로 보낸다. 예를 들어 기록 초기값은 다음과 같다.

```json
{ "kind": "snapshot", "items": [], "stream_id": null, "text": "", "busy": false, "tool": null, "queued": [] }
```

client 채널과 `chat`의 client/footer 필드는 위 루트 본문의 18판 배포 조건을 따른다.

### 4. 불러오는 중 바인딩 `loading` (38판, 제공자 대화와 클라이언트 채널 모드)

앱이 대화 기록을 다시 받는 동안(세션이나 대화 상대를 바꾸는 중 등) chat을 빼거나 notice 뼈대로 바꾸지 말고, chat을 그대로 둔 채 `loading`을 켠다. 입력 줄이 사라졌다 다시 나타나지 않는다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `loading` | 바인딩(리터럴 참거짓, `state`, `expr`, `client`) | 계산값이 `true`일 때만 불러오는 중. 생략하면 거짓 |

- 켜지면 대화 기록 칸만 쉘의 받는 중 뼈대로 바뀌고, 입력 줄은 같은 자리에 남는다. 쓰던 초안과 첨부는 그대로 두고 입력, 첨부, 보내기, 취소는 잠근다(잠긴 입력 줄은 흐리게 보인다). 기록과 입력 사이의 `footer`는 그동안 숨는다.
- 바인딩이 실패하거나 연결 로그인이 필요하면 기록 칸 가운데에 그 상태와 「다시 받기」, 「로그인」을 보이고 입력을 잠근다.
- client 채널 모드는 채널이 처음 붙을 때의 자체 불러오는 중과 `loading`을 함께 본다(둘 중 하나라도 켜지면 뼈대).
- 이 필드를 쓰면 값이 리터럴 `false`여도 `requires.blocks`를 38 이상으로 둔다. 필드가 없는 chat은 모드별 기존 판 그대로다.

```json
{ "type": "chat", "client": { "channel": "thread", "on_send": "send", "on_cancel": "cancel", "on_attachment": "attachment" }, "loading": { "client": "session_switching" } }
```

### 5. 대화 모음 (모듈 `agent` 5판)

`agent.collection`은 저장소 항목 하나를 읽는 식 바인딩이고, 모듈 `agent` 5판을 선언한 앱만 쓴다.

- 새 대화: 시작과 실행 전환에서 모음 값이 null이거나 빈 문자열이면 `collection`을 보내지 않고 서버 기본 모음을 쓴다. 값이 있으면 새 대화 요청의 `collection`으로 보낸다.
- 기존 대화 옮기기: 정합화가 대화 응답의 `collection`을 저장소 항목의 적용 기록(키별 revision과 값)과 함께 기억한다. 그 항목의 저장값이 바뀌어 정합화가 다시 돌 때, revision 키가 같고 값이 달라졌으며 모든 revision에 값이 있고 저장값이 비어 있지 않으면, 지금 모음과 다른 대화에만 `PatchThreadRequest.collection`을 보낸다.
- 옮기지 않는 때: 처음 기록할 때, 저장값을 지우거나 기본값으로 되돌릴 때, 바인딩이 가리키는 항목이 바뀔 때, 쉘 업데이트로 대화 설정 지문이 바뀔 때, 다른 설정만 바뀔 때, 작업 공간을 바꿀 때, 다시 연결할 때.
- 한 대화를 옮기지 못하면 `CONV_RECONCILE_COLLECTION_MOVE_FAILED`를 남기고 다른 대화 옮기기는 계속한다. 실패한 대화도 적용 기록을 남기므로, 그 항목의 다음 저장값 변경 때 다시 시도한다.
- 설정 화면: 저장값이 없을 때 앱의 모든 대화가 같은 모음이면 코어가 정합화에서 그 모음을 `storage.get` 응답의 `choice`에 싣는다. 설정 화면은 그 값을 선택지의 이름으로 보이고 「지금 대화 기준」이라 적는다. 대화가 없거나 모음이 섞여 있으면 지금처럼 기본값으로 보인다. 저장값 자체는 바꾸지 않는다.

