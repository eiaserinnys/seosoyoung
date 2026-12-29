---
title: kaleidoscope-app-data
description: 'kaleidoscope 앱 정의의 데이터 쪽 선언(파일, 연결, 공개 HTTPS 권한과 원천, 호출 수 세기, 쪽 넘김,
  설정과 문서 저장소, 서버 워커, 앱 자산)의 절차와 계약 요약. kaleidoscope-app 2단계와 5단계에서 부르며, 앱의 원천, 저장소,
  워커를 고칠 때 사용한다. 블록의 필드는 kaleidoscope-blocks 카탈로그다.

  '
tags:
- skill
- common-skill
- kaleidoscope-app-data
- skill-body
source_path: skills/kaleidoscope-app-data
id: pub_fd76a9890974
category: skill
subcategory: common
updated_at: '2026-12-15T05:08:29.209Z'
---

# kaleidoscope 앱 데이터와 저장소

kaleidoscope 앱 정의의 데이터 쪽 선언(권한, 연결, 원천, 호출 수, 쪽 넘김, 설정과 문서 저장소, 서버 워커, 앱 자산) 정본이다. `kaleidoscope-app` 2단계와 5단계에서 부른다. 계약 정본은 리포 main의 `crates/contract/src/data.rs`와 `app_storage.rs`이며 어긋나면 리포가 맞다. 식과 동작 문법은 `kaleidoscope-app` 4단계다.

## 1. 데이터를 어디서 받을지

- 창 사이 메시지 수신(`receive_message`, `onMessage`)은 개발 중이므로 런타임과 쉘 배포 전에는 사용하지 않는다(예정 형식은 카탈로그 「메시지 수신 계약」).

| 데이터 | 권한(`permissions`) | 읽는 법 |
|---|---|---|
| 디렉터 PC의 폴더와 파일 | `files`(`read`, `readwrite`). 실제 폴더는 기기마다 창에서 최초 1회 선택. `label`은 고르기 화면 이름. `scope: "pc"`(모듈 `files` 2판)는 `explorer` 전용. `readwrite` 폴더를 `folder` 블록에 두면 우클릭/단축키로 생성, 이름 변경, 이동, 복사, 삭제 지원(`files` 3판) | 블록 `folder` 파일 뿌리, 파일 자리, 원천 `folder`, `file` |
| 웹 서비스 API | `connection`(`read`는 GET만, `readwrite`는 동작에서 쓰기 메서드 허용). 서버 등록 연결 이름 참조 | 원천 `request`, 동작 `call` |
| 로그인 없는 공개 HTTPS API | `http` 권한(`id`, `label`, `base_url`, `paths`, 쓰기는 `"access": "readwrite"`), 모듈 `http` 1판(쓰기와 헤더는 3판) | `request` 원천 GET 직접 읽기, 헤더/쓰기는 client `http.request` |
| 기기 코어 성능 통계 | `profiler` 권한(`id`, `label`), 모듈 `profiler` 1판(v0.6.3+) | `request` GET `/snapshot`(선택 쿼리 `category`), `call` POST `/clear` 또는 `/benchmark` |
| 계정별 설정과 문서 | 없음. `storage` 선언(2절). `collection: true` 문서는 `folder` 블록 저장소 뿌리로 읽기(블록 13, `storage` 3판) | `$storage`, `set_storage`, 블록 `folder` |
| 창별 상태(선택, 검색어) | 없음. `state` 선언 | `$state`, `set_state` |

```json
"permissions": [
  { "module": "files", "id": "docs", "access": "readwrite", "label": "문서 폴더" },
  { "module": "connection", "id": "board", "connection": "board", "access": "read", "label": "카드 보드" }
]
```

- 파일 권한 `default_folder`(블록 47, `files` 4): `desktop`, `documents`, `downloads`, `pictures`, `music`, `videos` 중 하나(`scope: "pc"`와 병용 불가). `folder` 원천/파일 블록 앱은 기본 폴더 허용 또는 다른 폴더 선택 화면을 띄운다(`image`, `media` 블록만 쓰는 앱은 제외). 이미 고른 폴더가 우선한다.
- 설치 동의 창(v0.6.53+, 정본 `app/src/shell/install-scope.ts`): 권한 종류별 일상어 문장 옆에 `label`이 「왜 필요한지」로 붙으므로 `http`, `process`, `profiler`, `store`의 `label`은 짧은 명사구(예: 「동영상과 소리 변환」)로 쓴다. 창 밖에 닿지 않는 선언(`storage`, `client` 내부, `agent`)은 표시하지 않는다.

연결:
- 연결은 서버에 이름으로 등록(`list_connections`, `set_connection`)하며 앱 정의나 서버 `.env`에 주소, 토큰, 프로필, 폴더 id를 넣지 않는다.
- 로그인 서비스는 `oauth`가 기본이다(먼저 `/.well-known/oauth-authorization-server`에서 동적 등록/PKCE 확인). 로그인을 줄 수 없는 외부 서비스만 `relay`로 등록한다(헤더 `${env:}` 참조 거부, 비밀 헤더 값은 디렉터에게 확인).
- 쓰기는 `writable: true`, `paths`로 경로 접두어를 좁힌다. 새 연결 등록은 운영 변경이므로 디렉터 요청 범위에서만 한다.
- 서비스 하나에 `oauth` 연결 하나를 유지한다. 새 경로나 범위가 필요하면 기존 연결의 `paths`와 `scopes`를 넓힌다(`set_connection`, v0.6.106+에서 범위 확장 시 미로그인 기기에 재로그인 단추 표시). 스토어 설치는 기존 연결을 덮지 않으므로 같은 연결을 쓰는 스토어 앱의 `store.json` 정의를 일치시킨다.
- WebSocket(공동 편집 등)은 `oauth` 연결(`writable: true`, 소켓 경로 `paths` 포함) + `access: "readwrite"` + `client.realtime_permissions`에 권한 id 선언(블록 23, client 5, connection 3). 앱은 `connection.webSocketConstructor(id)` 사용(`relay` 불가), 숨김 시 끊고 복귀 시 재연결, `login_required` 시 `connection.login(id)` 호출(상세는 `kaleidoscope-blocks` 「실시간 연결」). 로컬 시험은 시험 쉘 `core/logins.json`에 시험 토큰을 넣어 시험 WebSocket 서버에 연결하며 운영 토큰을 복사하지 않는다.
- 공개 HTTPS `http` 권한의 `base_url`은 호스트만 있는 HTTPS origin, `paths`는 `/` 시작 경로 배열이다(인증, 비표준 포트, 사설 주소, 리다이렉트 금지). `request` 원천과 `call` 동작은 GET만 허용하며 쓰기는 client `http.request`를 사용한다.

원천(`sources`, 4판):

```json
"sources": {
  "cards": { "kind": "request", "permission": "board", "path": "/api/cards", "query": { "q": { "state": "q" } }, "refresh_secs": 60 },
  "detail": { "kind": "request", "permission": "board", "path": { "expr": "$state.card ? '/api/cards/' & $encodeUrlComponent($state.card)" } },
  "docs": { "kind": "folder", "permission": "docs", "recursive": true, "extensions": ["md"] },
  "log": { "kind": "file", "permission": "docs", "path": { "state": "log_file" }, "format": "text", "refresh_secs": 10 }
}
```

- 원천 이름: 소문자 시작, 소문자/숫자/`_` 1~32자(`$data.이름`). 권한 id는 소문자/숫자/`-`(`profiler`는 `_` 허용).
- `$data_meta.이름`: `state`, `updated_at`, `updated_time`, `stale`, `message`(재조회 실패 시 마지막 값 유지, `stale: true`).
- `request.path`는 `/` 시작, `file.format`은 `json`(기본) 또는 `text`, `folder`는 `{ name, path, kind(file|dir), ext, size, modified }` 배열(폴더 우선, `.` 시작 제외, 최대 5000개).
- 원천 값 자리 식은 `$state`와 `$storage`만 참조하며 null이면 호출을 건너뛴다.
- 자동 재조회: 입력 변경, `refresh` 동작, `refresh_secs`(10 이상), `file`/`folder`의 쉘 포커스 복귀. 코어는 보이지 않는 창, 비활성 탭, 접힌 섹션 전용 원천과 상류 값 없는 원천을 호출하지 않는다(포커스만 잃은 쉘은 보이는 상태).
- 한도: 원천 하나 16MiB, 연결 요청 60초, 식 하나 1초.

### 변경 알림으로 다시 받기 (계약 48, connection 4)

상류 변경 알림 SSE가 있는 `request` 원천은 `watch`를 기본으로 단다(`requires.modules.connection >= 4`).

- 최상위 `streams`: 이름마다 `permission`(읽기 connection 권한 id), `path`(고정 경로), `query`(선택, 고정 문자열 맵). 같은 연결의 같은 스트림은 앱이 달라도 `path`와 `query`를 동일하게 적어 기기 SSE를 공유한다.
- `request.watch`: `stream`, `on`(1개 이상 규칙, `event`는 SSE 이벤트명이며 `event` 없는 프레임은 `message`), 선택 `coalesce_secs`(초, 기본 2, 최소 1). 선택 `where`는 `data` JSON 최상위 필드와 바인딩 값을 비교(바인딩 null이면 무조건 일치; 해당 필드가 늘 실릴 때만 사용).
- 일치 알림이나 재연결 시 캐시를 건너뛰어 원천을 재조회하며 보임/쉼, 호스트 관문, 2쪽 미만 규칙을 따른다.
- `oauth` 연결만 지원(`relay`는 스트림 오류 후 주기 조회). `refresh_secs`는 안전망으로 600 이상 두며 호출 예산은 이 주기만 센다.
- 스토어 앱은 `store.json` `paths`에 스트림 경로를 포함하고 기존 연결은 `set_connection`으로 기존 설정을 보존하며 넓힌다.

예제(`examples/live-feed.json`):

```json
{
  "id": "live-feed",
  "name": "변경 알림 피드",
  "description": "상류 스트림의 알림이 오면 목록을 다시 받습니다.",
  "requires": { "blocks": 4, "modules": { "connection": 4 } },
  "permissions": [
    { "module": "connection", "id": "feed", "connection": "example", "access": "read", "label": "피드" }
  ],
  "streams": {
    "changes": { "permission": "feed", "path": "/events", "query": { "channel": "cards" } }
  },
  "state": { "kind": "card" },
  "sources": {
    "items": {
      "kind": "request", "permission": "feed", "path": "/items", "refresh_secs": 3600,
      "watch": {
        "stream": "changes", "coalesce_secs": 2,
        "on": [
          { "event": "message" },
          { "event": "update", "where": { "kind": { "state": "kind" }, "all": null } }
        ]
      }
    }
  },
  "ui": { "type": "text", "value": { "expr": "$data.items" } }
}
```

호출 수 예산:
- 호스트 공개 한도와 기본 화면 호스트별 분당 호출 수(`60 / refresh_secs` 합)를 먼저 계산한다. 6회 초과 시 `upload_app`/`preview_app`이 경고하고 기본 앱은 시험 실패한다(공개 한도가 낮으면 그쪽 우선, 예: GitHub 무인증 시간당 60회).
- 항목별 개별 원천 대신 묶음 요청을 쓰고, `refresh_secs`는 실제 변경 주기보다 짧게 두지 않는다(일간/연간 자료는 생략).
- 자주 바뀌는 값을 원천 `query`/`path`에 넣지 말고 받은 뒤 식에서 계산한다. 탭 전용 값은 그 탭 블록만 읽게 둔다(`$lookup($data, ...)` 등 `$data` 전체 참조 시 휴면 불가).
- 429, 418, `Retry-After`는 코어가 호스트 단위로 처리하며 마지막 값을 유지하고 `stale: true`로 둔다(앱 자체 재시도 금지).
- 동일 요청은 창 간 병합되며 TTL(`refresh_secs` 또는 300초) 내 재사용된다(`refresh`, 다시 받기 단추, `watch`는 캐시 우회).

목록 쪽 넘김(`page`, 블록 22, v0.6.24+):
- 상류가 쪽 넘김(커서, 쪽 번호, offset)을 제공하면 `request` 원천에 `page`를 선언한다. `limit`은 쪽 크기로만 쓰고 식에서 `[[0..49]]`나 `$i < 100`으로 잘라내지 않는다.
- `page`: `param`(다음 쪽 쿼리 키, 기존 `query`와 중복 금지), `next`(응답을 뿌리로 다음 쪽 값을 내는 JSONata 식; 문자열/숫자면 계속, null/false/빈 문자열이면 종료; `$loaded` 누적 수, `$pages` 받은 쪽 수), `items`(항목 배열 점 경로, 응답 자체가 배열이면 생략 또는 `""`).

```json
"documents": { "kind": "request", "permission": "pages", "path": "/api/dashboard/documents",
  "query": { "limit": "50", "q": { "expr": "$state.q != '' ? $state.q : null" } },
  "page": { "param": "cursor", "next": "nextCursor", "items": "items" } },
"stories": { "kind": "request", "permission": "hn", "path": "/api/v1/search", "query": { "hitsPerPage": "30" },
  "page": { "param": "page", "next": "page + 1 < nbPages ? page + 1 : null", "items": "hits" } },
"done": { "kind": "request", "permission": "inbox", "path": "/api/inbox", "query": { "status": "done", "limit": "100" },
  "page": { "param": "offset", "next": "$count($) < 100 ? null : $loaded", "items": "" } }
```

- 코어가 다음 쪽을 `items` 자리에 이어 붙이며 `list`, `table`, `feed`(`follow` 제외), 세로/격자 `virtual` `repeat`이 자동으로 끝 근처에서 다음 쪽을 불러온다(한 값이 쪽 넘김 원천을 둘 읽으면 자동 이어 받기 비활성).
- `query` 변경 시 첫 쪽부터 재조회, `refresh`는 받은 쪽 수만큼 재조회, 2쪽 이상 받은 원천은 `refresh_secs` 자동 재조회를 멈추고 `stale: true`가 된다. 다음 쪽 호출은 호출 예산에 넣지 않는다.
- 상류가 쪽 넘김을 주지 않으면 최대치로 받고, 내부 서비스(pages, 소울스트림, atom 등)에서 목록이 잘리면 서비스에 쪽 넘김 추가를 보고한다.
- 쪽 넘김 원천 비대상: `feed.follow`, 가로 `repeat`, 상위 요약 칸(별도 비페이지 원천 사용).

## 2. 설정과 문서 저장소 (storage, 6판)

계정과 앱별 서버 저장소다(창을 닫거나 다른 창에서 열어도 유지). 설정 항목은 `presentation: settings`로 선언하면 쉘이 「앱 설정」 화면을 자동 렌더링한다. 직접 설정 화면을 짓거나 창별 제목을 바꿀 때는 블록 19의 `settings.ui`, `settings.available`, `window_title`을 쓴다(정본 `kaleidoscope-blocks` 「앱 설정 트리와 창 제목 (19판)」).

```json
"storage": { "entries": [
  { "id": "page_size", "key": "settings/page-size", "kind": "json", "label": "한 번에 받을 수", "presentation": "settings",
    "description": "목록을 한 번에 받는 개수", "schema": { "type": "integer" }, "default": 50 },
  { "id": "status", "key": "settings/status", "kind": "json", "label": "처음 보일 상태", "presentation": "settings",
    "schema": { "type": ["string", "null"] }, "default": null,
    "choices": [ { "value": "running", "label": "진행" }, { "value": "done", "label": "완료" } ] },
  { "id": "memo", "key": "memo/{workspace_id}", "kind": "md", "label": "작업 메모", "presentation": "hidden", "default": "" }
] }
```

- `id`는 원천 이름 규칙, `key`는 경로(치환자 `{workspace_id}` 사용 시 작업별 분리).
- `json` 항목은 `schema`(`type`, `properties`, `required`, `additionalProperties`, `items`, `enum`, `uniqueItems`, `minLength`만 허용)와 `default` 필수, `md`는 문자열 `default` 필수. 한도는 각각 16MiB.
- 객체 `additionalProperties` 생략/`false`는 미선언 키 거부, 값 스키마(`{ "type": "string" }` 등)는 맵 값 검사, `true`는 거부.
- 설정 화면 매핑: boolean(토글), string/number/integer(입력), `enum`/`choices`(선택), string 배열(순서 목록), md(편집기), `[T, "null"]`(비우면 null). 객체와 그 밖의 배열은 `hidden`만 허용.
- `description`(120자 이하)이나 `choices`(배열 또는 `$data`/`$storage` 식; string, nullable string, string 배열 전용) 사용 시 `requires.modules.storage: 2`(기본은 `requires.blocks: 6`, `storage: 1`).
- 읽기 `$storage.id`, 쓰기 `set_storage`, md 문서는 `markdown.document: { "entry": "memo" }`.
- 문서 모음(`collection: true`, `kind: "md"`, `presentation: "hidden"`, `default: ""`, 블록 13, `storage: 3`): `folder.root: { "entry": "documents" }`, `markdown.document: { "entry": "documents", "doc": { "state": "current_document" } }`. 이름 변경은 키 이동(본문/revision 유지), 문서당 16MiB.
- 수정 시 기존 항목의 `key`, `kind`, json `type` 변경 불가, 저장값이 있는 항목 삭제 불가(새 항목 추가만 허용).
- MCP: `list_app_storage`, `read_app_storage`, `write_app_storage`(`expected_revision` 필수), `reset_app_storage`, 문서 모음 이름 변경 `move_app_storage`(문서 모음은 `entry_id`+`doc`, 고정 항목은 `doc` 생략). 기본 앱 저장소/워커 선언은 쉘이 동기화하며 MCP 도구로 읽고 쓴다.

### 서버 워커 (worker 1판)

- `worker`에 `runtime: "python3"`, `code`, `actions`, `secrets`, 선택 `schedule`, `watch_entries`를 둔다. 주기 실행 `enabled_entry`는 기본값 `false`인 전역 불리언 저장 항목. 화면 호출은 `[{"worker":{"action":"이름"}}]`. 시크릿은 `set_app_secret`으로 설정(재조회 불가).
- 표준 입력 JSON(`trigger`, `storage`, `secrets`, `state_dir`)을 받아 표준 출력 JSON(`result`, `set_storage`)을 반환한다. 실행 제한 60초.
- 코어 호출 쉬기/레이트 리밋 대기가 적용되지 않으므로 외부 429 수신 시 주기를 끝내고 `Retry-After` 시각을 `state_dir` 파일에 기록해 대기한다.
- `webhook`은 `token_secret` 필수(누락 시 `APP_DEFINITION_WEBHOOK_TOKEN_SECRET_REQUIRED`), 선택 `enabled_entry` 가능. `http_response`로 즉시 응답하고 `defer`로 action을 후속 실행한다.
- 내부 앱 호출은 `calls`에 대상 앱 id를 선언하고 `kaleidoscope_worker.call_app` 또는 `read_app_storage`를 쓴다(자기 호출, 순환, 4앱 초과 거부).

### 앱 자산 (assets 1판)

앱 정의 `assets`에 `{ "id": "아이디", "version": 1 }` 선언 후 미디어 자리에서 `{ "asset": "아이디" }`로 참조한다. 개인 자산은 `upload_asset`(id, 판, `format`: `svg`/`png`/`webp`/`jpeg`/`gif`/`html`/`javascript`, SHA-256, `source`, `license`, `data_base64`) 또는 `upload_app.asset_uploads` 트랜잭션으로 올린다(동일 id/판은 내용과 메타 일치 시만 재업로드). 조회는 `list_assets`, `get_asset`, `builtin-` 접두어는 쉘 내장 자산 예약이다.

