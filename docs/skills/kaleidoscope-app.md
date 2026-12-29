---
title: kaleidoscope-app
description: 'kaleidoscope 쉘에 띄울 앱(앱 정의 JSON)을 만들거나 고쳐 레지스트리에 올리는 절차. 블록 고르기, 데이터
  원천과 JSONata 식, 설정과 문서 저장소, 확장자 연결, 로컬 시험 쉘 확인, upload_app까지 다룬다. 「kaleidoscope 앱
  만들어」, 「쉘에 ~ 띄워 줘」, 작업 PAS가 디렉터의 도구 앱을 만들거나 고칠 때 사용한다. 쉘 자체(블록, 코어, 서버) 개발은 대상이 아니다.

  '
tags:
- skill
- common-skill
- kaleidoscope-app
- skill-body
source_path: skills/kaleidoscope-app
id: pub_3edc777a645d
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.048Z'
---

# kaleidoscope 앱 만들기

데스크톱 쉘 kaleidoscope에 띄울 앱을 만들거나 고쳐 레지스트리에 올리는 절차다. 앱은 블록 UI와 선택 클라이언트 로직을 선언하는 앱 정의 JSON 하나다. 서버는 `<KALEIDOSCOPE_URL>`이고 도구는 kaleidoscope MCP(서소영, 서소영 lite 프로필)다.

정본은 MCP `upload_app` 입력 스키마와 kaleidoscope 리포 main의 `crates/contract/src/lib.rs`(앱 정의, 블록), `data.rs`(원천, 식, 동작, 데이터 모양), `app_storage.rs`(저장소)다(어긋나면 리포가 맞다). 기본 앱(`explorer`, `md-editor`, `html-report`, `web-browser`, `agent`, `calculator`, `weather`) 정의는 리포 `apps/`, 예제는 `examples/`에 있다(`agent` 목록은 저장소 `settings/agents`). 앱 출처는 셋이다: 기본 앱(`builtin`, 리포 `apps/` 정본), 스토어 앱(`origin` 있음, 스토어 원본 정본. 개인 스토어는 비공개 리포의 `apps/<id>/`), 커스텀 앱(출처 없음, 레지스트리 정본, `upload_app`으로 수정).

## 0. 먼저 정할 것

- 쉘은 범용만 담는다. 특정 서비스 이름, API 경로, 데이터 모양, 애셋은 앱 정의와 서버 연결 설정에만 둔다. 블록이 모자라면 다른 블록으로 흉내 내지 말고 부족한 점을 보고한다(블록 확장은 도메인 중립 부품/옵션 일반화로 진행).
- 거르기, 엮기, 묶기, 모양 바꾸기는 JSONata 식으로 한다. 다단계 호출이나 주기 실행은 서버 Python `worker`를 선언하며 시크릿 값은 앱 정의에 적지 않는다. 로그인 없는 공개 HTTPS 헤더/쓰기(ETag + `If-Match` 조건부 쓰기 등)는 worker 없이 client `http.request`(모듈 `http` 3판, 윈도우 쉘 v0.6.63+, `requires.blocks >= 46`)로 처리한다(worker는 내장 서버 PC에 Python이 없으면 실패).
- 시험은 로컬 시험 쉘(7단계)에서 한다. 운영 서버에는 디렉터가 쓸 앱만 올리고 시험용 앱은 끝에 `delete_app`으로 지운다(10단계). 디렉터 PC 창 띄우기는 디렉터 요청 시에만 한다.

## 1. 있는 앱부터 본다

- `list_apps`로 기존 앱을 확인하고 있으면 `get_app`으로 정의를 받는다. 수정 경로는 출처로 결정한다.
  - `origin` 없는 커스텀 앱: 같은 `id`로 `upload_app`(새 버전 생성, 열린 창 자동 전환).
  - `origin` 있는 스토어 앱: `upload_app` 금지(수정본이 되어 스토어 업데이트 중단). 스토어 원본을 고쳐 새 판을 낸 뒤 `update_app_from_store`로 반영한다(`kaleidoscope-store` 2절, 6절; 개인 스토어는 비공개 리포 PR 머지).
  - `modified: true` 스토어 앱: 수정 내용을 스토어 원본에 반영한 뒤 `update_app_from_store(replace: true)`로 되돌린다.
- `builtin: true` 기본 앱은 `upload_app`과 `delete_app`이 거부하며 `get_app`은 식별 정보만 준다. 리포 `apps/`에서 수정해 쉘 새 판으로 배포한다.
- 창 화면 커멘트가 있으면 고치기 전에 `list_app_comments(app_id=...)`와 `get_app_comment(comment_id, image: true)`로 확인한다. 새 판 반영 후 `reply_app_comment`로 답하고 `resolve_app_comment(comment_id, resolved: true, fixed_app_version: 새 판)`로 닫는다(앱은 커멘트 접근 불가).
- 새 앱 `id`는 소문자, 숫자, `-` 1~64자, `name`은 짧은 한국어 이름, `description`은 한 줄이다.
- 최상위 키: `id`, `name`, `description`, `requires`, `permissions`, `state`, `sources`, `streams`, `storage`, `client`, `worker`, `opens`, `single_window`, `ui`(미선언 필드 거부).
- `window_size`(`{ "width": 정수, "height": 정수 }`, 블록 세트 42): 새 창 초기 크기(생략 시 880x600). 최소 창 360x240 미만이면 `APP_WINDOW_SIZE_TOO_SMALL`, 판 미달이면 `APP_WINDOW_SIZE_VERSION_LOW`. 작은 도구는 내용에 맞게 지정해 빈 여백을 줄인다.
- `single_window`(불리언, 블록 세트 54): 참이면 같은 데스크톱에 창 하나만 열고 이미 열려 있으면 기존 창을 복원해 최상위로 올린다. 기본값 거짓은 직렬화하지 않는다(판 54 미만에서 명시적 거짓은 `APP_SINGLE_WINDOW_VERSION_LOW`). 단일 뷰/콘텐츠 앱(앱스토어, 날씨, 성능 통계, 대시보드)은 `"single_window": true`(`requires.blocks >= 54`), 다중 대상 앱(편집기, 브라우저, 계산기, 탐색기)은 멀티 윈도우로 둔다.
- 기존 HTML/JS 웹 앱 이식은 아래 절차를 따른다. 화면은 범용 블록, 엔진은 창별 client JS로 옮기고 원본 HTML을 sandbox나 앱 전용 iframe에 통째로 넣지 않는다.

```link
pick: catalog
axis: [kaleidoscope.port]
note: 기존 웹 앱을 원본과 같게 옮기는 절차, 함정, 원본 대조 시험
```

## 2. 데이터를 어디서 받을지

권한, 연결, 원천, 호출 수, 쪽 넘김과 5단계의 저장소, 워커, 자산 선언의 정본은 아래 스킬이다.

```link
call: kaleidoscope-app-data
when: 권한, 연결, 원천, 저장소, 워커, 자산을 선언할 때
```

### 서버 자료의 실시간 갱신

서버 자료를 보이는 `request` 원천은 상류 변경 알림 스트림이 있으면 `watch`를 기본으로 단다(`streams` 선언, `requires.modules.connection >= 4`). 같은 연결의 같은 스트림은 앱이 달라도 `path`와 `query`를 똑같이 적어 기기 연결을 공유한다. `refresh_secs`는 안전망으로 600 이상 두고, `where`는 알림 필드가 늘 실릴 때만 쓴다. 스토어 앱은 `store.json` `paths`에 스트림 경로를 포함하고, 기존 연결은 `set_connection`으로 기존 설정을 보존하며 넓힌다(`kaleidoscope-app-data` 1절).

## 3. 블록 고르기

블록과 필드별 블록 세트 판과 쉘 판 정본은 아래 카탈로그 루트의 「판과 모듈」 표다. `requires.blocks`는 이 표로 정하고 블록별 상세는 샤드(`compile_subtree`)에서 읽는다.

```link
pick: catalog
axis: [kaleidoscope.block]
note: 쉘의 범용 빌딩 블록과 블록이 받는 데이터 모양
```

- 흔한 꼴: 목록+상세는 `split`(`row`), 도구 막대+목록은 `stack`(`column`, `gap: none`), 다중 화면은 `tabs`, 상세는 `properties`와 `section`. 반응형 분할은 `split.column_below`(27) 한 번만 적고 `when` 중복 금지. 검색형 선택은 `input.options`(33), 날짜/시각은 `input.kind` `date`/`time`(35), 작은 정수는 `spin`(31). 이름 추가/수정은 대화상자 대신 `tree` 바로 입력과 `section` 이름 바꾸기(60)를 쓴다.
- `requires.blocks`는 사용한 블록/필드 중 최고 판, `requires.modules`는 사용한 권한/블록 모듈(`files`, `connection`, `web`, `agent`, `storage`, `store`, `shell` 등)과 판이다. `folder` 파일 뿌리는 `files`, 문서 모음 뿌리는 `storage: 3` + `collection: true` 항목이 필요하다. `shell.open`, `shell.add_shortcut`, `$shell.desktop_shortcut_app_ids`는 `requires.modules.shell: 1`이 필요하다. 필요 이상 높게 적으면 하위 판 기기에 배포되지 않는다.
- 화면 맨 위에 `metrics`나 카드 줄로 현재 선택, 개수, 탭 내용을 요약하지 않는다(`metrics`는 수치 자체가 앱 본론일 때만).

### 화면 배치는 앱 디자인 지침으로

화면 배치(화면 꼴, 단추, 이름표, 크기 조절, 상태 위치, 탭/대화상자, 글 줄이기)는 앱 디자인 지침을 따른다. 블록 한계로 어긋나는 것은 앱에서 흉내 내지 않고 지침 10절 쉘 결함 번호로 보고한다. 올리기 전 지침 9절 상태별 화면을 찍어 판정한다(7단계).

## 4. 바인딩, 식, 동작

`repeat` 항목 바인딩과 동작은 블록 카탈로그를 따른다.

상태: `state`에 블록과 동작이 쓰는 모든 키를 기본값과 함께 선언한다(창별 독립, 서버 저장, 64KiB 한도). 선택/입력 값만 두고 받은 데이터는 담지 않는다.

값 자리(4판 블록):
- 리터럴: `"제목"`, `[...]`, `{...}`(`state`, `expr`, `client` 키 하나만 가진 객체는 리터럴 불가).
- 상태: `{ "state": "q" }`
- 식: `{ "expr": "JSONata 식" }` (정의 업로드 시 구문 검사).

식 변수: `$state`, `$data.이름`(반드시 이 꼴로 써야 로딩/실패/로그인 필요 상태가 바인딩됨), `$data_meta.이름`, `$storage.항목`, `$shell.desktop_shortcut_app_ids`(읽기 전용, `shell: 1`), 동작 내부 전용 `$event`, `$item`, `$modifiers`. 입력 문서 `$`는 비어 있다.

JSONata 주의사항:
- 단건 결과는 배열을 벗기므로 식 내부에서 다시 배열로 다룰 때는 `[...]`로 감싼다.
- 객체 `.{ "key": id, "title": title }`, 필터 `[status = 'done']`, 정렬 `^(>updatedAt)`, 그룹 `{ status: $ }`, 연결 `&`, 조건 `a ? b : c`, 지역 변수 `( $q := $lowercase($state.q); ... )`.
- URL 경로 인코딩은 `$encodeUrlComponent`, 숫자 문자열화는 `$string`, 좁은 `meta` 시각은 `$substring(modified, 0, 10)` 또는 `$fromMillis($toMillis(t), '[M01]/[D01] [H01]:[m01]', '+0900')`로 축약한다.
- null 비교는 `$state.card = null`(`$exists`는 null도 참).

동작(`on_select`, `on_change`, `on_click`, `on_submit`):
- 짧은 꼴 `{ "set_state": "키" }`: 이벤트 값을 키에 저장.
- 배열 꼴은 순차 실행, 하나 실패 시 중단:
  - `{ "set_state": "키", "value": 바인딩 }` (`value` 생략 시 `$event`, `null`은 비우기)
  - `{ "refresh": ["원천"] }` (빈 배열은 전체 원천, 완료 대기)
  - `{ "call": { "permission": "board", "method": "POST", "path": 바인딩, "query": { ... }, "body": 바인딩 } }` (비-GET은 `readwrite` 권한 + 쓰기 허용 연결 필요; 응답 본문 미사용이므로 뒤에 `refresh` 배치)
  - `{ "set_storage": { "entry": "항목", "value": 바인딩 } }` (`value` 생략 시 `$event`)
  - `{ "shell.open": { "app_id": 바인딩 } }` (`requires.modules.shell: 1`)
  - `{ "shell.add_shortcut": { "app_id": 바인딩 } }` (`requires.modules.shell: 1`)
- 글 복사 `{ "copy_text": 바인딩 }`: 아이콘 `button.on_click`(블록 18, v0.6.19+), `list`/`table`/데이터 `tree`/`feed`의 `item_menu[].on_select`(블록 20, v0.6.21+)에서 단독 사용. 메뉴에서는 `{"item":"필드"}`만 허용(`{"expr":"..."}` 거부), `confirm.body`도 `{"item":"title"}` 지원. 쉘 기본 행 복사와 좌클릭 동작을 중복하지 않으며 항목 선택 기준은 앱 디자인 지침 12절을 따른다. 단추 복사 성공 시 아이콘이 1.5초 체크로 바뀐다(고른 항목 복사는 `on_select`로 상태에 담아 `{ "state": 키 }`로 읽음).

```json
"on_select": [
  { "set_state": "card", "value": { "expr": "$item.key" } },
  { "set_state": "draft", "value": "" }
]
```

## 5. 저장소, 워커, 자산, 아이콘과 스토어

저장소(`storage`), 서버 워커(`worker`), 자산(`assets`)은 `kaleidoscope-app-data` 2절을 따른다.

앱 열기 격자 아이콘과 숫자 배지, 정적 스토어 앱 선언은 아래 스킬이 정본이다(새 앱에는 아이콘 필수).

```link
call: kaleidoscope-app-launcher
when: 아이콘이나 배지를 달거나 스토어를 읽는 앱을 만들 때
```

### 창 단위 클라이언트 로직 (12판)

클라이언트 선언, 격리 실행, 출력과 동작, 표면, 파일, process, 실시간 연결, 같이 보기 API, 판과 모듈 요건의 정본은 카탈로그 `kaleidoscope-blocks` 루트의 「12판 클라이언트 출력과 동작」이다.

## 6. 파일을 여는 앱 (opens, 3판)

창 드롭은 최상위 `file_drop` 선언(블록 세트 45, client 7, `kaleidoscope-blocks` 「12판 클라이언트 출력과 동작」).

탐색기 더블클릭 연결:

```json
"opens": { "extensions": ["md"], "permission": "docs", "state": "current_file" }
```

- `permission`은 탐색기 폴더를 이어 받을 `files` 권한, `state`는 연 파일 경로를 받을 상태 키다.
- client로 파일을 읽는 앱은 `opens.state`와 `files.grant`가 준비되면 `files.open`으로 읽고 성공/실패 뒤 입력 상태를 `null`로 비운다(`client.state_keys`에 그 키 선언, client 7). 비우기 쓰기가 반영되기 전 옛 값이 다시 올 수 있으므로 입력이 `null`이 된 것을 보기 전에는 같은 값을 재처리하지 않는다.
- 폴더 칸이 있는 앱은 허용 폴더 안의 `opens.state` 파일을 「연 파일」에 더하지 않고 그 폴더로 이동해 고른다(`앱 디자인 지침` 「도구 앱」).
- `set_state`(선택, `requires.blocks` 15): 파일 열 때 함께 쓸 창 상태(`state` 선언 키 필수, `opens.state`와 중복 거부, 예: `"set_state": { "source": 1 }`).
- 탐색기가 `scope: pc`에서 열면 해당 파일의 부모 폴더가 권한으로 들어오고 상태 키에는 파일 이름이 들어가며, 같은 폴더의 다른 파일은 같은 창에서 열린다. 같은 확장자 앱이 여럿이면 디렉터가 메뉴에서 고른다.

## 7. 시험

`preview_app` 식 확인과 로컬 시험 쉘 화면 검증 절차는 아래 스킬이 정본이다.

```link
call: kaleidoscope-app-test
when: 올리기 전에 식과 화면을 시험할 때
```

## 8. 올리기와 띄우기

- `upload_app(definition, open, workspace_id)`: `open`(기본 참)은 디렉터가 띄워 달라고 했을 때만 참으로 두고, 작업 PAS는 지시된 `workspace_id`를 넣는다. 결과의 `version`, `unchanged`, `open_sent_to`, 받지 못한 기기 목록을 확인해 미지원 기기가 있으면 쉘 업데이트 필요를 알린다. 이미 올린 앱을 다시 띄울 때는 `open_app`을 쓴다.
- 커스텀 앱을 스토어 앱으로 전환할 때(디렉터 개인 앱은 개인 스토어): 스토어 반영 후 `update_app_from_store(app_id, store_url, replace: true)` 호출(창 id와 저장값 유지; `consent_required`면 디렉터에게 쉘 확인 창 승인 요청).
- 띄운 뒤 `get_workspace`로 창 표시, 창 상태, 고른 폴더, 식과 원천 오류(`data_errors` + `device_name`, `devices`의 연결/표시 여부)를 확인한다. 오류 `code`는 `에러코드 카탈로그`에서 조회한다. 폴더 권한/oauth 최초 로그인 안내는 디렉터에게 전달한다.

공개 스토어 PR 출품/검토는 아래 스킬을 따른다.

스토어 배포는 별도의 비공개 운영 스킬을 따릅니다.

## 9. 고치기

- `get_app`으로 현재 정의를 받아 고친다(커스텀은 같은 `id`로 `upload_app`, 스토어 앱은 스토어 원본 수정).
- 창 상태는 새 정의의 `state` 키만 남고 새 키는 기본값으로 채워진다. 옛 상태 값으로 새 키를 계산하려면 `state_migrate`(`requires.blocks` 15, 예: `{ "source": "$state.current_file != null ? 1 : 0" }`)를 둔다(판 올릴 때 옛 상태에 없던 키만 계산, 식 간 참조 불가, 새 창 미실행, 실패 시 기본값). 권한 `id`와 모듈이 같아야 고른 폴더가 유지된다.
- 화면 지적 시 `get_workspace`로 활성 기기(`connected`와 `active`가 참) 오류와 창 상태를 읽고 `preview_app(app_id, window_id)`로 식 결과를 확인한다.
- 같이 보기 지원 환경에서는 사용자가 창 제목 줄의 같이 보기를 켠 뒤 `get_shared_view` -> `read_window(window_id)`(기본 `image: false`, `view_id`와 번호 요소 조회) -> `act_window(window_id, view_id, action)`(새 `view_id`와 `mode`: `diff`/`full`/`unchanged` 확인) 순으로 조작한다.
- 시각 확인이나 canvas/격리 프레임(`sandbox`, `html_view`) 좌표 조작 시에만 `image: true`로 그림과 `geometry`를 받는다(`point`는 픽셀 좌표). `settled: false`, `applied: true` 오류, 시간 초과 뒤에는 재실행 전 창을 다시 읽는다. 같이 보기 꺼진 창과 파일/실행 허용 화면은 사용자가 직접 조작한다.
- 오류 코드(`{영역}_{동작}_{원인}`)는 재현 전에 atom `에러코드 카탈로그`(`search_cards(query=코드, root_node_id=<PRIVATE_NODE_ID>)`)로 조회한다(정본은 리포 `crates/contract/src/errors/`).

## 10. 지우기

- `delete_app(app_id)`로 레지스트리 앱을 삭제한다(열린 창 닫힘, `closed_windows` 반환, 오프라인 PC는 재연결 시 반영).
- 같은 `id`로 재업로드하면 판 번호가 이어지고 앱 저장소 값도 유지된다.
- 디렉터가 쓰는 앱은 요청 시에만 지운다(스토어 앱은 앱스토어나 스토어 원본에서 제거).

## 11. 보고

앱 기능 한두 줄, 열린 위치(작업, 데스크톱), 최초 1회 할 일(폴더 선택, 로그인), 받지 못한 기기, 시험 화면 증거를 보고한다(앱 정의 전문 생략).

## 12. 대화 모음 (에이전트 제공자, agent 모듈 5판)

- 앱 정의에 특정 모델 이름을 적지 않는다. 모델 순서 기본값은 `["default"]`로 두고 선택 가능한 모델은 대화 제공자 목록에서 받는다.
- 에이전트 제공자 응답 `bindings`에 `collection`을 둘 수 있다(`requires.modules.agent: 5`, 쉘 v0.6.126+, `{ "expr": "$storage.collection" }`).
- 새 대화 생성 시 값이 비어 있거나 null이 아니면 함께 전송한다.
- 해당 저장 항목 값이 바뀌면 쉘이 다른 모음에 있는 기존 대화만 PATCH로 옮긴다(쉘 업데이트, 다른 설정 변경, 작업 공간 전환, 재연결, 값 삭제/되돌림에서는 이동 안 함).
- 개별 이동 실패 시 `CONV_RECONCILE_COLLECTION_MOVE_FAILED`를 남기고 나머지를 계속 처리하며 다음 변경 때 재시도한다.
- 설정 화면에서 저장값이 없고 앱 대화가 모두 같은 모음이면 `storage.get` 응답의 `choice`로 그 모음을 보이고 「기본값」 대신 「지금 대화 기준」으로 표시한다(대화가 없거나 섞여 있으면 「기본값」, 저장값 변경 없음).

