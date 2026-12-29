---
title: CATALOG.md
description: ''
tags:
- catalog-body
- kaleidoscope-blocks
source_path: catalogs/kaleidoscope-blocks/CATALOG.md
id: pub_1547105b5c8b
category: catalog
subcategory: common
updated_at: '2026-12-03T10:38:34.322Z'
---

# kaleidoscope-blocks (kaleidoscope 쉘의 빌딩 블록)

kaleidoscope 앱 정의의 `ui`에 쓰는 블록의 카탈로그다. 블록마다의 쓰임, 필드, 예시는 이 카드의 하위 카드 다섯 장(샤드)에 있다. 앱 정의 전체(권한, 원천, 식, 동작, 저장소, 확장자 연결, 시험과 올리기)의 절차는 공통 스킬 `kaleidoscope-app`이다.

정본은 kaleidoscope 리포의 `crates/contract/src/lib.rs`(`Block`과 딸린 타입)와 `crates/contract/src/data.rs`(블록이 받는 데이터 모양)이고, MCP `upload_app`의 입력 스키마가 같은 타입에서 나온다. 이 카탈로그는 그 요약이라 어긋나면 리포가 맞다. 기존 개인 앱 호환을 위해 구형 블록 이름(`file_tree`, `markdown_editor`, `markdown_view`, `code_editor`, `code_view`, `agent_chat`, `agent_session`, `keypad`)과 옛 `tree.root` 파일 트리 wire를 입력 별칭으로 받지만, 새 정의는 아래 정본 이름으로 쓴다.

## 블록을 고르기 전에

- 블록은 쉘에 든 범용 부품이고, 앱은 고르고 엮기만 한다. 색, 크기, 여백, 글꼴, 글자 선택은 쉘이 정한다(목록과 흐름 항목의 `color`, 배지 색만 예외). 본문, 표와 속성의 값, 입력은 끌어서 복사되고 단추, 탭, 목록 행, 도구 막대 안의 글은 선택되지 않으니(쉘 v0.6.3부터) 복사할 값을 도구 막대나 목록 제목에만 두지 않는다. 원하는 모양을 만들 블록이 없으면 다른 블록으로 흉내 내지 말고 무엇이 모자란지 보고한다. 새 블록이나 블록 확장을 제안할 때도 특정 앱 이름이나 도메인 용도(`keypad`, `agent_chat`, `file_tree` 등)로 짓지 않고, 화면 부품의 역할로 일반화하며 원천(`file`/`document`/`value`, `items`/`root`)과 편집 여부(`read_only`)는 한 블록의 슬롯과 옵션으로 합친다.
- `tabs`의 안 보는 탭과 접힌 `section`의 자식은 그려지지 않고, 그 안에서만 쓰는 원천은 코어가 부르지 않는다. 탭을 열면 그때 받는다. 그래서 탭 원천은 그 탭의 블록만 읽게 둔다.
- `canvas.surface`와 `anchor.id`의 유일성은 동시에 마운트될 수 있는 항목끼리만 검사한다. `when` 조상 목록에 따른 세부 판정은 각 블록 설명에 있다.
- 블록마다 처음 생긴 판이 있다. 앱 정의의 `requires.blocks`는 쓴 블록과 필드의 판 가운데 가장 높은 값 이상이어야 한다(검사가 거부한다). 디렉터 PC의 쉘이 그 판을 그리지 못하면 서버가 그 앱을 그 PC에 보내지 않으므로, 필요한 것보다 높게 적지 않는다.
- 1~3판 블록(`split`, 옛 `tree.root` 폴더 모드, `explorer`, `web_view` 등)은 창 상태를 `{ "state": 키 }`로 읽고 `{ "set_state": 키 }`로만 쓴다. 새 `tree`는 데이터 모드이고 파일과 저장소 문서 트리는 `folder`를 쓴다. 4판 블록의 값 자리는 바인딩(리터럴, `{ "state": 키 }`, `{ "expr": "JSONata 식" }`)이고 이벤트 자리는 동작이다. 바인딩, 식, 동작의 규칙은 스킬 `kaleidoscope-app`에 있다.
- 블록이 쓰는 상태 키는 모두 앱 정의 `state`에 기본값과 함께 선언한다. 모르는 필드를 적으면 검사가 거부한다.
- 목록은 끝까지 이어 받는다(블록 세트 22, 쉘 v0.6.24). `list`, `table`, `feed`(`follow` 제외), 세로와 격자의 `virtual` `repeat`이 쪽 넘김(`page`)을 선언한 원천을 읽으면 끝에서 다음 쪽을 받아 이어 붙인다. 블록에 적을 필드는 없고 선언은 원천에 한다(스킬 `kaleidoscope-app-data` 1절). 개수로 잘라 끝내는 목록을 짓지 않는다.

## 하려는 것으로 고르기

| 하려는 것 | 블록 | 판 | 샤드 |
|--|--|--|--|
| 두 영역을 나란히 두고 경계를 끌어 크기 조절 | `split` | 1 | 배치 |
| 위아래나 좌우로 쌓고 남는 자리 채우기, 가로 항목 줄바꿈, 가운데 정렬 | `stack` | 4, `wrap` 14, `place` 18 | 배치 |
| 항목마다 블록을 반복해 목록이나 격자 표시 | `repeat` | 14 | 아래 반복 절 |
| 조건과 너비가 맞을 때 자식 표시 | `when` | 14, 폭 조건 19, 폭 기준 68(미출시) | 배치 |
| 내용이 있는 대화상자 열고 닫기 | `dialog` | 14, 버튼 라벨 16, 확인 단추 19 | 배치 |
| 앵커를 기준으로 단계별 안내 | `tour`, `anchor` | 14, tour 라벨 16 | 배치 |
| 여러 화면을 탭으로 | `tabs` | 4, 탭 라벨 16 | 배치 |
| 검색창, 고르기, 단추를 한 줄에 | `toolbar` | 4 | 배치 |
| 제목 달린 구역, 접기와 머리 동작 | `section` | 4, `actions` 14 | 배치 |
| 항목 목록, 묶음 목록, 그림 격자 | `list` | 4, `disabled` 40, `image_shape` 67, 3줄 배지·접힘 묶음·`strip` 72 | 데이터 보기 |
| 열이 있는 표, 머리로 정렬, 자료로 정하는 열과 칸 고르기 | `table` | 4, 동적 열과 칸 선택 24, 열 정렬 값 `sort_field` 62 | 데이터 보기 |
| 이름과 값의 상세 | `properties` | 4, label 바인딩, swatches, rows 19 | 데이터 보기 |
| 계층 데이터 트리(`items`) | `tree` | 4, `image_shape` 67, `subtitle` 67 | 데이터 보기 |
| 목록 안에서 이름을 바로 쳐 넣거나 고치고, 끌어서 순서와 부모 옮기기 | `tree`의 `editing`, `on_edit`, `on_move`, `section`의 `menu`, `editing` | 60 | 데이터 보기, 배치 |
| 기기 파일 또는 저장소 문서 모음 트리 | `folder` | 13 | 문서, 파일, 미디어 |
| 대화, 대사, 로그처럼 이어지는 글(문단 나란히, 복사 단추) | `feed` | 4(`columns`, `copy` 7) | 데이터 보기 |
| 글이나 마크다운 한 덩이, 눌렀을 때 동작 | `text` | 4, 동작 14 | 데이터 보기 |
| 값과 최대치가 있는 진행 표시 | `progress` | 14, `label_position` 68(미출시) | 데이터 보기 |
| 정보, 오류, 로딩 안내와 선택 동작 | `notice` | 18 | 데이터 보기 |
| 수치와 상태 타일 | `metrics` | 9 | 데이터 보기 |
| 시계열 선, 영역, 막대, 캔들 | `chart` | 9, 쌓은 막대와 수 형식과 고른 칸 62 | 데이터 보기 |
| 위도와 경도 지점과 선택 | `map` | 10 | 아래 지도 절 |
| 클라이언트 픽셀 표면 | `canvas` | 12, `loading` 19 | 데이터 보기 |
| 시간축 구간, 파형, 마커 편집과 보이는 시간 구간 조절, 날짜 일정표(간트) | `timeline` | 12, `viewport`, `controls` 14, `scale: "dates"` 34 | 데이터 보기 |
| 글 입력과 검색, 수치 제한과 커밋 제어 | `input` | 4, 수치 필드 14, 라벨과 placeholder 16, `columns` 19 | 입력과 동작 |
| 수치 범위 또는 Clock 재생 위치 선택 | `slider` | 11, Clock 값 14, 라벨 16 | 입력과 동작 |
| 색상 선택 | `color` | 11, 라벨 16 | 입력과 동작 |
| 드롭다운이나 한 줄 선택지 | `select` | 4, 라벨과 placeholder 16 | 입력과 동작 |
| 켜고 끄기 | `toggle` | 4, 라벨 16 | 입력과 동작 |
| 단추(아이콘, 확인 대화상자, 변형과 눌림 상태) | `button` | 4, `variant`, `pressed` 14, `preview`, `prefix` 19 | 입력과 동작 |
| 키보드 단축키가 있는 단추 격자 | `button_grid` | 9 | 입력과 동작 |
| 글을 클립보드에 복사하는 단추 | `button` + 동작 `copy_text` | 18 | 입력과 동작 |
| 설치된 앱 열기나 활성 데스크톱에 바로가기 추가 | `button` + 동작 `shell.open`, `shell.add_shortcut` (`$shell.desktop_shortcut_app_ids`) | 모듈 `shell` 1 | 입력과 동작 |
| 사용자가 고른 앱 정의 파일을 이 기기에 가져오기 | `button` + 동작 `shell.import_app` | 모듈 `shell` 2 | 입력과 동작 |
| 폴더 트리와 내용, 확장자로 다른 앱 열기 | `explorer` | 3(필드 5) | 문서, 파일, 미디어 |
| 마크다운 편집 또는 읽기(`file`, `document`, `value`, `read_only`) | `markdown` | 1(`value` 4, `document` 6) | 문서, 파일, 미디어 |
| HTML 문서와 코멘트 검토(`document`) 또는 HTML 파일과 값 보기(`file`, `value`) | `html_view` | 6/10 | 문서, 파일, 미디어 |
| 코드와 설정 파일 편집 또는 로그 보기(`file`, `value`, `read_only`) | `code` | 4 | 문서, 파일, 미디어 |
| 이미지 보기, 확대, 자르기 | `image` | 4 | 문서, 파일, 미디어 |
| 소리와 영상 재생 | `media` | 4 | 문서, 파일, 미디어 |
| 상호작용 HTML | `sandbox` | 11 | 문서, 파일, 미디어 |
| 웹 페이지 | `web_view` | 3 | 웹과 대화 |
| 작업 대화 제공자(`agent`), 기기 로컬 코딩 에이전트 또는 client 채널로 채팅 | `chat` | 2(제공자), 8(로컬 에이전트), 18(client 채널과 footer) | 웹과 대화 |

## 판과 모듈

| 블록 세트 | 더한 것 |
|--|--|
| 1 | `split`, 옛 `tree.root` 폴더 모드(입력 별칭), `markdown`(`file` 모드) |
| 2 | `chat`(제공자 대화 모드) |
| 3 | `web_view`, `explorer`, 앱 정의 `opens` |
| 4 | `stack`, `tabs`, `toolbar`, `section`, `list`, `table`, `properties`, `tree`(`items` 데이터 모드), `feed`, `text`, `input`, `select`, `toggle`, `button`, `code`, `markdown`(`value` 모드), `image`, `media`, 앱 정의 `sources` |
| 5 | `explorer`의 `folder`, `on_folder`, `view`, `on_view` |
| 6 | `markdown`의 `document`, `html_view`, 앱 정의 `storage`와 `agent` |
| 7 | `feed`의 `columns`, `copy` |
| 8 | `chat`(로컬 에이전트 세션 모드), 모듈과 권한 `local_agent` |
| 9 | `metrics`, `button_grid`, `chart`, 모듈 `http`, `assets` |
| 10 | `map`, `feed`의 중첩 스레드(`children`, `depth`, `collapsible`) |
| 11 | `sandbox`, `slider`, `color`, `input.rows` |
| 12 | `canvas`, `timeline`, `client` 1판, 동적 단추 label/icon, color.disabled, input/select.label, 묶음 선택지 |
| 13 | `folder`(파일 권한 또는 저장소 문서 모음 뿌리), `markdown` `document`의 `doc` |
| 14 | `repeat`, `when`, `dialog`, `tour`, `anchor`, `progress`; `stack.wrap`, `section.actions`, `text.format`의 `time`과 클릭 동작, `input.min/max/step/format/commit/focus/on_cancel`, `button.variant/pressed`, `timeline.viewport/on_viewport/controls`와 항목 `resize_start_only`; 앱 `messages`, `locale`, `shortcuts`; client 2 lifecycle과 surface, `http.read`, `blobs`, `files.save_prompt`, `files.truncate`, host share와 `keep_awake` |
| 15 | `tabs`의 `header`, `keep_mounted`, `collapsible`, `folder`의 `header`, 앱 정의 `state_migrate`, `opens.set_state` |
| 16 | `tabs[].label`, `toggle.label`, `slider.label`, `color.label`, `input.label`과 `input.placeholder`, `select.label`과 `select.placeholder`, `dialog.close_label`과 `dialog.cancel_label`, `tour.labels.previous`, `next`, `done`, `skip`를 바인딩으로 확장. 평문 문자열은 그대로 받으며, 객체 바인딩을 쓰는 앱은 `requires.blocks: 16`을 선언 |
| 17 | 모듈 `process` 1과 권한 `process`, `client.process_permissions`로 client 3에서 프로그램 실행을 허용 |
| 18 | `stack.place: "center"`, `notice`, `chat.client`와 `chat.footer`, `select.disabled`, `toggle.disabled`; client 4의 `channels`, `chat.publish`, 앱 작성 지침과 같이 보기 준비, process 도구 중계, 폴더 선택과 grant 알림, 동작 `copy_text` |
| 19 | 앱 정의 `settings`(`ui` 블록 트리, `available` 바인딩)와 `window_title`(`title`, `meta` 바인딩), `dialog.on_confirm`, `dialog.danger`, `input.columns`, `button.preview`, `button.prefix`, 바인딩 `PropertyField.label`, `format: "swatches"`, `properties.layout: "rows"`, `canvas.loading`, `when.min_width`, `when.max_width`, `stack.align`, repeat 템플릿의 `{ "message": { "item": 경로 } }`; 새 필드 기본값은 직렬화하지 않고 `when`은 value 또는 폭 조건 중 하나 이상을 요구 |
| 20 | `repeat.grid.item_width`(자동 열의 칸 최소 폭), `list`, `table`, `tree`, `feed`의 항목 행 우클릭 메뉴 `item_menu` |
| 21 | `input`, `select`, `slider`, `color`의 이름표 자리 `label_position`(`inline` 기본, `top`, `hidden`), `slider.show_value` |
| 22 | `request` 원천의 쪽 넘김 `page`와 `list`, `table`, `feed`, `virtual` `repeat`의 끝까지 이어 받기 |
| 23 | client 5의 실시간 연결: `client.realtime_permissions`, 모듈 `connection` 3, `connection.webSocketConstructor(id)`와 `connection.login(id)` |
| 24 | `table`의 바인딩 `columns`, `selection: "cell"`과 `$event` `{row, column}`, `row_header`, 칸 형식 `content`와 열 `max_lines` |
| 25 | `input.read_only`(편집만 막고 글 선택과 복사는 둠) |
| 27 | `split.column_below`(분할이 받은 폭이 그 값보다 좁으면 좌우 분할을 위아래로 쌓아 스크롤), `repeat.gap`(항목 사이 간격 `none`, `small`, `medium`, `large`) |
| 28 | `button.description`(올림이나 키보드 초점에 쉘 툴팁으로 보이는 설명) |
| 29 | client 6의 메시지 받기: `client.capabilities`의 `receive_message`와 `window.kaleidoscope.onMessage` |
| 31 | `input.spin`(숫자 입력 칸 끝의 누르고 있을 수 있는 위아래 단추) |
| 33 | `input.options`, `input.options_only`(글로 거르는 선택지 목록과 설명), `select` 선택지의 `description` |
| 34 | `timeline.scale: "dates"`(날짜 일정표, 간트), `lanes`, `today`, `off_days`, 트랙 `meta`와 `image`, 항목 `muted` |
| 35 | `input.kind`의 `date`와 `time`(ISO 값, 월 달력과 시간 목록, `min`, `max`, 시간 `step`) |
| 39 | 앱 정의의 숫자 배지 `badge` |
| 40 | `list.disabled`(행 선택, 미디어 미리보기, 빼기와 메뉴 잠금) |
| 42 | `button.variant`의 `row`(줄 단추), 앱 정의 `window_size`(처음 창 크기) |
| 43 | `list` 묶음의 `key`, `status`, `action`과 `group_actions` |
| 44 | `list.select_on_focus`, 단축키의 `pick_files`와 `save_file` |
| 45 | 앱 창의 파일 드롭 `file_drop`(client 7 필요) |
| 46 | `list` 항목 `icon`, 격자 `item_width`, 아이콘 이름 15개 |
| 47 | 파일 권한 `default_folder`(files 4 필요) |
| 48 | `input.disabled` |
| 49 | `list.selection: "multiple"`, `on_activate`, 항목 `selectable` |
| 50 | `list.current`, `stack.scroll_reset` |
| 52 | 기기 저장소에 든 파일을 그리는 미디어 원본 `blob`(앱 정의 `client.device_storage` 필요) |
| 53 | 확장 아이콘 13개(`scissors`, `flip-horizontal-2`, `gauge`, `repeat`, `list-video`, `music-2`, `images`, `timer`, `audio-lines`, `scissors-line-dashed`, `fast-forward`, `repeat-2`, `list-music`)를 `list`, `button`, `button_grid`가 받는다 |
| 54 | 앱 정의 `single_window`(같은 데스크톱에서 창 하나만 열어 기존 창을 맨 위로 올림) |
| 55 | 데이터 `tree`의 항목 확인 칸(`TreeItem.checked`, `on_check`)과 처음부터 펼치기(`default_expanded`) |
| 56 | `repeat` 템플릿 안 블록의 행 동작(`tree`, `list`, `table`의 `on_select` 등)이 `$item`으로 반복 항목 대신 누른 행을 넘긴다. 반복 항목은 클라이언트 동작 context의 `parent_item` |
| 57 | 문서 모음에 아직 없는 문서를 `markdown` 블록이 빈 문서로 열고 처음 고칠 때 만든다 |
| 58 | `table`의 `content` 칸 값 `muted`(덜 띄는 칸) |
| 59 | 확인 칸이 있는 데이터 `tree`(`on_check`)에서 `checked`가 있는 행은 자식이 있어도 펼침 화살표 다음에 확인 칸을 그리고, 행 본문을 누르면 고르기만 한다(펼치고 접기는 화살표와 방향키). `checked`가 없는 묶음 행은 예전처럼 누르면 펼치고 접는다 |
| 60 | 데이터 `tree`의 바로 입력(`TreeItem.editing`, `on_edit`, `on_edit_cancel`)과 끌어 옮기기(`on_move`), `section`의 머리 메뉴(`menu`)와 제목 자리 이름 바꾸기(`editing`, `on_edit`, `on_edit_cancel`) |
| 61 | 데이터 `tree`의 빈 자리 한 줄(`empty_text`). 쉘 v0.6.99 |
| 62 | `chart`의 쌓은 막대(`stacked`), 수 형식(`number_format`), 고른 칸(`selected`), 리터럴 계열 색(`color`)과 `table` 열의 정렬 값(`sort_field`). 쉘 v0.6.104 |
| 63 | 미디어 원본 `app_icon`(설치된 다른 앱의 아이콘, store 권한 필요)과 그 모양으로 바뀐 `$apps[].icon`. 쉘 v0.6.107 |
| 72 | `list`의 제목 앞 배지 `lead_badges`, 부제 아래 줄바꿈 `chips`, 묶음 `collapsible`과 `collapsed`, 가로 그림 띠 `layout: "strip"`(미출시) |
| 68 | 대화 블록 입력창 위 고정 자리 `input_header`, 진행 막대 이름표 위치 `label_position`, `when.width_scope`로 입력창 위 영역의 폭 기준(미출시, PR #619) |
| 67 | 목록과 데이터 트리의 줄 앞 그림 모양(`image_shape`), 데이터 트리 항목의 그림(`TreeItem.image`)과 제목 아래 둘째 줄(`TreeItem.subtitle`). 쉘 v0.6.126 |

블록 세트 67은 쉘 v0.6.126(261120)부터, 63은 쉘 v0.6.107(261112)부터, 62는 쉘 v0.6.104(261112)부터, 60은 쉘 v0.6.97(261110)부터, 59는 쉘 v0.6.89(261109)부터, 58은 쉘 v0.6.88(261109)부터, 57은 쉘 v0.6.86(261109)부터, 56은 쉘 v0.6.84(261109)부터, 55는 쉘 v0.6.83(261109)부터, 42는 쉘 v0.6.61(261106)부터, 35는 쉘 v0.6.35(261105)부터, 34는 v0.6.34(261105)부터, 33은 v0.6.33(261105)부터, 31은 v0.6.32(261105)부터, 26~28은 쉘 v0.6.30(261105)부터, 21과 22는 쉘 v0.6.24(태그 v0.6.24, 261104)부터, 20은 v0.6.21(261104)부터, 19는 v0.6.20(261104)부터, 18은 v0.6.19(261103)부터 그린다. 그보다 옛 쉘에는 그 판의 앱이 전달되지 않는다.

- 모듈은 `requires.modules`에 적는다. `files` 1~4(폴더 권한, 2판은 내 PC 범위, 3판은 `folder`의 쓰기 조작, 4판은 기본 폴더), `web` 1(`web_view`), `agent` 1~5(제공자 `chat`, 4판은 기존 대화 연결과 `agent.attached_instructions_template`, 5판은 대화 모음 `collection`과 기존 대화 옮기기), `connection` 1~4(연결 권한, 3판은 client 실시간 연결, 4판은 변경 알림 `streams`와 request 원천의 `watch`), `storage` 1~3(저장소와 문서 모음), `http` 1~3(공개 HTTPS 읽기, 3판은 client `http.request`의 헤더와 쓰기), `assets` 1(선언한 자산), `profiler` 1(기기 코어 성능 통계), `store` 1~4(스토어 목록, 상세, 설치와 삭제, 4판은 설치의 `replace`로 스토어 판 바꾸기와 삭제의 `allow_custom`으로 커스텀 앱 지우기), `shell` 1~2(설치된 앱을 여는 `shell.open`, 활성 데스크톱에 바로가기를 더하는 `shell.add_shortcut` 동작과 읽기 전용 상태 `$shell.desktop_shortcut_app_ids`, 2판은 앱 정의 파일을 가져오는 `shell.import_app`), `client` 1~7(창별 격리 로직, 채팅 채널, 지침과 파일 권한, 5판은 실시간 연결, 6판은 메시지 받기, 7판은 파일 드롭과 권한 파일 열기), `process` 1~2(프로그램 실행, 2판은 권한의 프로그램마다 허용)이다. 앱은 쓰는 블록과 필드 가운데 가장 높은 판을 `requires.blocks`에 선언한다.
- 디렉터 PC의 쉘이 몇 판을 그리는지는 `list_devices`에 나오지 않는다. `upload_app` 결과의 「받지 못한 기기」로 안다.

## 반복 (14판)

`repeat`는 `items` 객체 배열의 각 항목에 `template` 블록을 그린다. `key`는 각 항목에 유일한 문자열 또는 숫자 필드 이름이다. `layout`은 `row`, `column`, `grid`이며 격자는 `grid.columns`에 양의 정수나 `"auto"`를 둔다. 자동 열에서 `grid.item_width`(20판)는 칸 최소 폭 단계(`small` 128px, `medium` 160px 기본값, `large` 240px)를 고른다. 고정 열 수에는 쓸 수 없다. 생략하면 medium과 같으며 이전 앱의 배치는 바뀌지 않는다. 많은 항목은 `virtual: true`로 보이는 행만 그린다. `gap`(27판)은 항목 사이 간격을 `stack`의 `gap`과 같은 단계(`none`, `small`, `medium`, `large`)로 정하고 세로 줄, 가로 줄, 격자의 가로세로 모두에 쓴다. 생략하면 이전 간격 그대로다(격자 `medium`, 줄은 0). 간격은 `gap` 하나가 정하고 템플릿 블록에 여백을 더하지 않는다. `follow_key`에 항목 키를 바인딩하면 해당 행을 따라가고, 사용자가 스크롤한 뒤 `follow_pause_ms` 동안 멈춘다.

템플릿 값의 `{ "item": "name" }`은 현재 항목의 점 경로, 중첩 반복 안 `{ "parent_item": "name" }`은 바로 바깥 항목을 읽는다. 동작의 `$item`은 현재 반복 항목이다. 클라이언트 동작 context에는 `item`, `parent_item`, `key`, `index`가 담긴다. 다만 템플릿 안 블록이 자기 행을 넘기는 동작(`tree`, `list`, `table`, `feed`의 `on_select`, `tree`의 `on_check` 등)에서는 `$item`과 context의 `item`, `key`가 누른 행이고 `parent_item`이 반복 항목이다(56판 쉘부터, 그 전 쉘은 반복 항목을 넘긴다). 동작 식에서는 반복 항목을 읽지 않으니 필요한 값은 행 항목에 넣는다. `button_grid`는 단추 자신을 `$item`으로 쓰므로 반복 템플릿에 둘 수 없다. 반복 안에는 `button`을 쓴다.

항목이 없고 더 받을 쪽(`more`)도 없는 반복은 같은 `stack`에 가운데 쌓기(`place: center`)가 보이면 칸째 접혀 남는 높이와 간격을 그 쌓기에 내준다. 그래서 빈 상태 글은 반복 곁에 `when`(항목 0개)으로 감싼 가운데 쌓기에 두면 남은 자리 한가운데에 선다. 반복이 채움 칸(`fill`)이어도 같다. 반복을 `when`으로 감싸지 않는다. 불러오는 중과 오류 표시는 반복이 제자리에 그린다. 가운데 쌓기가 없으면 빈 반복은 자리를 지켜 아래 칸이 올라오지 않는다. 격자의 자동 열 수는 화면을 그리기 전에 재므로 항목이 들어오는 첫 프레임부터 열이 맞다(쉘 v0.6.90, 카드 #1126, 블록 세트 판은 그대로).

```json
{ "type": "repeat", "items": { "state": "rows" }, "key": "id", "layout": "column", "virtual": true,
  "template": { "type": "input", "value": { "item": "name" }, "on_change": { "client": "edit" } } }
```

## 여러 블록이 같이 받는 모양

- 배지(`Badge`): 글만(`"진행 중"`) 또는 색을 붙여(`{ "text": "진행 중", "color": "#315da8" }`). 색은 `#rgb`나 `#rrggbb`이고 글자 대비는 쉘이 맞춘다. `list`, `tree`의 항목, `table`의 `badge` 칸, `properties`의 `badge` 값이 받는다.
- 미디어 원본(`MediaRef`): `{ "permission": 권한 id, "path": 경로, "query": { 키: 글 }, "crop": { "x": 0, "y": 0, "w": 1, "h": 0.5 } }`, 앱이 선언한 불변 자산 `{ "asset": id, "version": 판 }`, 기기 저장소 파일 `{ "blob": 키, "crop": { "x": 0, "y": 0, "w": 1, "h": 0.5 } }`, 설치된 다른 앱의 아이콘 `{ "app_icon": 앱 id, "app_version": 판 }` 가운데 하나다. 자산 판을 생략하면 앱 `assets`의 선언 판을 쓴다. `files` 경로는 고른 폴더 기준이고 `connection`과 `http`는 `/`로 시작한다. `crop`은 원본 가로와 세로에 대한 비율이다. `blob`은 `client.device_storage`를 선언한 앱이 `blobs.put`으로 저장한 키이며 그 창의 현재 앱 정의 저장 범위에서 찾는다. 키는 선언한 `prefixes` 안의 상대 키이고 실제 파일 확장자를 보존해야 한다. 소리와 영상은 범위 전송으로 재생하고 그림은 `data.media`의 20MiB 규칙으로 불러온다. 이 모양은 블록 세트 52 이상이고 앱은 `requires.blocks`를 52 이상으로 둔다. `app_icon`은 `$apps` 항목의 `icon`이 내는 모양이고, 그리는 창의 앱이 store 권한을 선언하고 `requires.blocks`를 63 이상으로 둔다(쉘 v0.6.107). 그 판이 아이콘을 선언하지 않았거나 불러오지 못하면 `list`의 아이콘 배치(`layout: "icons"`)는 항목 `icon`이나 기본 격자 그림을 그린다.
- 배열 자리에 낱개가 오면 하나를 담은 배열로 본다. null은 빈 배열이며 `list.items`의 명시적 null은 목록 자체를 숨긴다. JSONata는 결과가 하나뿐이면 배열을 벗기기 때문이다.
- 모양이 틀린 항목은 그리지 않고 모르는 필드는 넘긴다. 같은 목록 안에서 `key`는 겹치지 않게 한다.
- 식의 값이 아직 없으면(원천을 받는 중, 받기 실패, 로그인 필요) 블록이 그 자리에 불러오는 모습, 오류와 다시 받기, 로그인 단추를 스스로 보인다. 앱이 그런 상태 화면을 따로 짓지 않는다.

## 9판 블록

- `metrics`: `items`는 `{ "label": 글, "value": 숫자나 글, "unit": 글, "subtext": 글, "tone": 결, "align": "start" 또는 "end", "featured": 참거짓, "badge": 배지, "image": MediaRef }` 배열이다. `columns`는 선택 열 수다. 단일 항목과 `featured`는 대표 타일이다.
- `button_grid`(별칭 `keypad`): `columns`, `buttons`, `on_press`를 받는다. 단추는 `key`, `label`, 선택 `sublabel`, `icon`, `variant`, `span`, `disabled`, `shortcut`을 쓴다. `$event`는 key, `$item`은 단추 객체다. 키와 단축키는 겹치지 않고 span은 열 수 이하여야 한다.
- `chart`: `kind`는 `line`, `area`, `bar`, `candlestick`, `height`는 `compact`, `medium`, `tall`이다. `series`는 `{ "key": 글, "name": 글, "points": [{ "x": 글, "y": 숫자나 null, "label": 글 }] }` 배열이고 `y_unit`은 선택 단위다. `on_select`의 `$event`는 x, `$item`은 `{ "series": key, "x": x, "y": y, "label": label }`이다. null은 선과 영역을 끊는다. 62판부터 `bar`의 `stacked`, `number_format`(Intl 수 형식), `selected`(고른 시점 `x`)를 쓴다(데이터 보기 샤드).

```json
{ "type": "metrics", "items": [{ "label": "합계", "value": 42, "unit": "건" }] }
```

```json
{ "type": "button_grid", "columns": 2, "buttons": [{ "key": "1", "label": "1", "shortcut": "1" }], "on_press": { "set_state": "key" } }
```

```json
{ "type": "chart", "kind": "area", "series": [{ "key": "s", "name": "값", "points": [{ "x": "월", "y": 3 }, { "x": "화", "y": null }] }] }
```

## 지도 (10판)

`map`은 세계 지도나 3D 지구본(`projection`: `"equirectangular"` 기본, `"globe"`) 위에 `points`(별칭 `markers`) 지점을 표시한다. `points`는 바인딩이며 각 지점은 필수 `key`, `lat`(-90~90), `lng`(-180~180)과 선택 `label`, `sublabel`, `size`(0 이상), `tone`(`default`, `muted`, `positive`, `warning`, `negative`, `error`), `badge`를 받는다. `selected`가 있을 때는 상태 값과 키가 같은 지점만 선택 표시한다. 일치하는 지점이 없으면 선택 표시는 없고 첫 지점의 정보를 보여 준다. `selected`는 상태 참조, `on_select`는 동작이며 `$event`는 키, `$item`은 지점 전체다. `height`는 `compact`, `medium`, `tall`이다.

```json
{ "type": "map", "points": [{ "key": "a", "lat": 37.5, "lng": 127.0, "label": "지점" }], "selected": { "state": "point" }, "on_select": { "set_state": "point" } }
```

## 이 쉘에서 본 것

- 261030 로컬 시험 쉘(main 5a37133): `text`에는 안쪽 여백이 없어 `split` 칸에 바로 두면 글이 칸 경계에 붙어 그려진다. 배치 블록(`split`, `stack`, `section`)도 여백을 주지 않는다. `properties`, `tree`, `feed`, 탭 패널, 도구 막대는 제 여백이 있다. 앱은 여백을 정할 수 없으니 그대로 두고 보고한다. 쉘 v0.6.3부터 탭 패널 안에서는 탭 줄이 탭과 첫 내용 사이 간격을, 패널이 좌우 여백을 맡아 안쪽 블록이 여백을 더하지 않는다.
- 쉘의 아이콘 타일 부품 `.ks-icon-tile`은 런처 격자뿐 아니라 바탕화면 바로가기 격자용 `.is-desktop` 변형을 함께 지원한다.

## 샤드

| 샤드 | 블록 |
|--|--|
| 배치 | `split`, `stack`, `tabs`, `toolbar`, `section` |
| 데이터 보기 | `list`, `table`, `properties`, `tree`, `feed`, `text`, `metrics`, `chart` |
| 입력과 동작 | `input`, `select`, `slider`, `color`, `toggle`, `button`, `button_grid`, 동작 `copy_text`, `shell.open`, `shell.add_shortcut`(`requires.modules.shell: 1`, `$shell.desktop_shortcut_app_ids`), `shell.import_app`(`requires.modules.shell: 2`) |
| 문서, 파일, 미디어 | `folder`, `explorer`, `markdown`, `html_view`, `sandbox`, `code`, `image`, `media` |
| 웹과 대화 | `web_view`, `chat` |

11판 블록과 HTML 자산은 쉘 v0.6.3(261102)부터 쓴다. 13판 `folder`는 13판을 지원하는 쉘에서 쓴다. 쉘 v0.6.12와 v0.6.13은 14판을 보고하지만, 배포 뒤 추가된 14판 필드를 읽지 못한다. 계약이 알 수 없는 필드를 거부하므로 14판의 새 필드를 쓰는 앱은 `requires.blocks: 15`를 선언하고 블록 세트 15를 보고하는 쉘에서 쓴다. 그보다 낮은 쉘에는 해당 앱이 전달되지 않는다.


## 메시지 받기 (29판, client 6)

다른 창이 보내는 글(시안과 리포트의 「에이전트에게 보내기」처럼)은 쉘 설정의 「기본 에이전트」로 고른 앱의 창만 받는다. 앱 정의에 대화 제공자 `agent`가 있는 앱은 따로 선언하지 않아도 받는 앱이고 대화로 받는다. 창 스크립트(client)로 대화하는 앱은 `client.capabilities`에 `receive_message`를 선언하고 `requires.blocks` 29 이상, `requires.modules.client` 6 이상을 둔다. 둘 다 있으면 대화 제공자 경로가 먼저다.

초기 코드에서 `window.kaleidoscope.onMessage(async (message) => ({ status: "accepted" }))`를 한 번 등록한다. `message`는 `{request_id, text}`다. 받아서 처리를 시작했으면 `{status: "accepted"}`(접수, 답변 완료가 아님), 아직 받을 수 없으면 `{status: "not_ready", reason}`을 돌려준다. `reason`은 사용자가 할 일을 한 문장으로 쓴다(예: 「에이전트 창에서 에이전트와 작업 폴더를 고른 뒤 다시 보내세요」). 쉘은 not_ready면 그 창을 앞으로 가져오고 보낸 쪽에 `SHELL_MESSAGE_SEND_NOT_READY`와 이 안내를 보인다. handler는 오래 걸리는 일을 기다리지 말고 5초 안에 답한다. 선언하지 않은 앱에는 `onMessage`가 없다. 받는 창이 없으면 쉘이 보낸 창의 데스크톱에 연 뒤 보낸다. 기본 앱 「에이전트」가 처음 기본값이다.

## 12판 클라이언트 출력과 동작

AppDefinition.client가 선언한 outputs는 `{ "client": "이름" }` 바인딩으로 블록에 연결한다. 클라이언트 입력과 코어 명령에서는 client 출력을 참조하지 않는다. JavaScript 자산은 text/javascript, 최대 5MiB다. 창마다 격리 실행하며 Client, PickFiles, SaveFile 동작과 허용 목록 브리지를 쓴다. 상세 선언과 파일 동작은 kaleidoscope-app의 창 단위 클라이언트 로직 절, 블록 필드는 데이터 보기 및 입력과 동작 샤드를 따른다.

창 본문에 파일을 놓아 받으려면 앱 정의 최상위에 `"file_drop": {"accept": [{"mime": "image/*", "extensions": ["png"]}], "multiple": false, "client": "load"}`를 둔다. `requires.blocks: 45`, `requires.modules.client: 7` 이상과 `client.actions`의 같은 동작 이름이 필요하다. 쉘은 놓인 파일 전체를 검사하고 허용하면 `{cancelled: false, files}`를 동작의 event로 보낸다. 파일 선택의 이벤트와 같은 모양이며 `files.read(file.id)`로 읽는다. 형식, 개수, 폴더, 파일당 512MiB 한도를 위반하면 전체를 거절한다. `html_view`와 `sandbox`의 격리 프레임 위에 직접 놓은 파일은 창 드롭으로 전달되지 않으므로 프레임 밖의 창 본문에 놓는다. 41판은 계약만 포함하므로 창 드롭을 쓸 수 없다. 해당 판의 쉘이 배포된 뒤 쓴다.

### 창 단위 클라이언트 로직 (12판)

`requires.blocks: 12`, 모듈 `client: 1`, `assets: 1`을 선언한다. `client`는 `runtime: "javascript"`, 불변 JavaScript 자산 `entry: { id, version }`, 이름별 바인딩 `inputs`, 이름별 `{ default: 값 }`인 `outputs`, 허용 `actions`, 코어 동작 `commands`, 허용 `state_keys`, `storage_entries`를 가진다. 창마다 sandbox iframe에서 실행되며 출력은 `{ "client": "이름" }`으로 블록에 연결한다. client 입력과 코어 명령은 client 출력을 참조하지 않는다.

JavaScript 자산은 format `javascript`, MIME `text/javascript`, 최대 5MiB다. `window.kaleidoscope.publish(patch)`로 출력을 갱신하고 `handle(name, listener)`로 동작, `surfaces.on(id, listener)`로 표면을 받는다. 14판 표면은 `canvas`, `cssWidth`, `cssHeight`, `dpr`, `visible`, `resize`를 제공한다. 크기 또는 가시성 변화는 `resize` EventTarget의 `resize` 이벤트로 알리고, 떨어지면 리스너에 null을 보낸다. `visible`이 거짓인 표면의 그리기 루프를 멈추고, 재연결 시 새 표면에서 재개한다. SDK 정본은 리포 `ui/src/blocks/sandbox-frame.ts`, `ui/src/runtime/client-runtime.ts`다. `window.kaleidoscope` 호출이 거절되면 받은 `Error`의 `id`에 에러코드, `code`에 분류가 있다. 앱 코드가 `id`로 가를 수 있고, 처리하지 않은 코드는 카탈로그 `에러코드 카탈로그`에서 찾는다.

14판 앱의 `shortcuts`는 `{ "code": "KeyZ", "modifiers": ["primary"], "action": { "client": "undo" } }`처럼 선언한다. `primary`는 기기의 Ctrl 또는 Cmd이고 수정 키는 정확히 일치해야 한다. 현재 창이 맨 앞이고 글 입력과 조합 입력 중이 아닐 때 실행하며 대화상자, 안내와 메뉴가 우선이다. `button_grid`와 겹치면 앱 선언이 우선한다. `pick_files`와 `save_file`도 44판부터 단축키 action에 단독으로 지정할 수 있다.

동작 context의 `modifiers`는 `{shift, alt, ctrl, meta}` 불리언이다. 선언형 동작의 식에서는 `$modifiers`로 읽으며 전달값이 없으면 모두 false다. 값 자리의 식에서는 읽지 않는다. client 2의 `onLifecycle(listener)`는 `{visible, focused, viewport:{width,height,coarse_pointer}, phase}`를 알린다. phase는 `ready`, `change`, `closing`이고, 숨겨졌을 때 그리기를 멈추는 것은 앱이 결정한다. 종료 알림에서 시작한 저장은 기존 저장 비우기가 기다린다. 이 기능은 14판 통합과 쉘 배포 뒤 쓴다.

이 기능은 14판 필드를 포함하는 쉘을 필요로 한다. `requires.blocks: 15`, `requires.modules.client: 2`를 선언한다.

공개 HTTPS 바이트는 `client.http_permissions`에 앱의 `http` 권한 id를 적고 `http.read({permission, path, query})`로 받아 `{bytes: ArrayBuffer, mime}`을 쓴다. 공개 호스트와 선언한 경로만 읽으며 응답은 16MiB까지다. 공개 바이트를 읽을 때는 `requires.modules.http: 2`도 선언한다.

헤더를 달거나 쓰는 요청은 `http.request({permission, method, path, query, headers, body})`로 보낸다(모듈 `http` 3판). 윈도우 쉘에서는 v0.6.63부터 동작한다. v0.6.52~0.6.62는 `http.read`와 함께 SHELL_IPC_HANDLE_HEADER_INVALID로 실패하므로 쓰는 앱은 `requires.blocks`를 46 이상으로 둔다. 답은 `{status, headers, bytes, mime}`이고 412, 404, 500 같은 상태도 오류가 아니라 `status`로 온다. 던지는 것은 권한, 입력, 전송 실패뿐이다. `headers`의 이름은 소문자이고 같은 이름은 `, `로 이어지며 `set-cookie`는 빠진다. GET이 아닌 메서드는 그 `http` 권한에 `"access": "readwrite"`가 있어야 하고 앱이 `requires.modules.http: 3`을 선언해야 한다. `body`는 문자열(UTF-8로 보냄) 또는 ArrayBuffer이고 Content-Type은 헤더로 직접 준다. GET에는 본문을 줄 수 없다. 인증과 전송 계층 헤더(Authorization, Cookie, Host, Origin, Referer, User-Agent, Content-Length 등과 `proxy-`, `sec-`로 시작하는 이름), 메서드 우회 헤더의 CONNECT, TRACE, TRACK은 거부된다. 헤더는 32개, 값은 8KiB, 본문과 응답은 16MiB까지다. 2xx 쓰기 뒤에는 같은 권한의 원천 캐시가 비워지니 화면 원천은 `refresh` 동작을 건 client 명령으로 다시 받는다. 조건부 쓰기는 GET으로 받은 `headers.etag`를 PUT의 `If-Match`에 싣고, 412면 다시 받아 병합한 뒤 쓴다(시도 횟수를 정해 둔다). 서비스에 따라 ETag를 받으려면 요청 헤더가 필요하다(Firebase Realtime Database는 `X-Firebase-ETag: true`).

창을 닫을 때 남은 쓰기가 있으면 `onLifecycle`의 `closing`에서 저장 Promise를 돌려준다. 쉘은 그 Promise를 5초까지 기다리고, reject 되거나 시간을 넘기면 창을 닫지 않는다. 돌려주지 않으면 GET 응답을 받기 전에 프레임이 사라져 마지막 고침을 잃는다. 쉘 업데이트 재시작도 같은 대기를 거치므로, 저장이 실패할 수 있는 앱이 계속 거부하면 창도 못 닫고 고칠 쉘도 못 받는다. 첫 닫기만 거부해 안내하고 그 뒤 새 고침이 없으면 다음 닫기는 네트워크를 기다리지 않고 놓아 준다. 돌려준 Promise는 4초 안에 스스로 끝낸다. 끝나지 않은 Promise는 다음 닫기의 대기에도 남아 그 닫기까지 막는다(카드 #1024, 2026 마일스톤 engine.js `flushForClose`).

`client.device_storage: {"prefixes":["cache/"]}`를 선언하면 `blobs.put({key, bytes})` 또는 `blobs.put({key, file_id})`, `blobs.open({key})`, `blobs.list({prefix})`, `blobs.remove({key})`를 쓸 수 있다. `open`은 창에서 `files.read(file.id)`로 읽는 파일 핸들이며 없으면 null이다. 바이트는 기기마다 서버와 앱별 폴더에 남고 다른 기기에 동기화되지 않는다. 파일은 512MiB까지다. 블록 세트 18과 client 4에서는 `client.device_storage.scope`를 둘 수 있다. 생략하면 `"app"`으로 같은 앱의 창들이 저장을 함께 쓰고, `"window"`면 같은 키도 창마다 따로이며 창을 닫거나 그 창이 든 데스크톱이나 작업을 지우면 코어가 그 창의 파일을 지운다. 서버를 바꿨다 돌아오면 같은 창이 같은 파일을 읽는다. 대화 기록과 첨부처럼 창에 딸린 자료는 `"window"`로 둔다.

`files.save_prompt({suggested_name, mime})`는 선언한 client 동작 안에서 저장 대화상자를 열고 파일 핸들 id 또는 취소 시 `null`을 돌려준다. `files.write`, `files.close`, `files.abort`로 저장한다. `files.truncate(sink, size)`는 현재 창이 연 출력의 길이를 바꿔 같은 대상을 다시 쓸 수 있게 한다. 개별 파일은 512MiB까지다.

`files.open({permission, path})`은 client 7에서 현재 창에 허용된 folder 범위 `files` 권한의 상대 경로를 열고 `ClientFile`을 돌려준다. 사용자 조작 안에서만 호출할 필요는 없으며 `files.read(file.id)`로 바이트를 읽는다. 탐색기에서 여는 client 앱은 `opens.state` 경로와 `files.grant(permission)`이 준비되면 열기를 시도하고, 성공이나 실패 뒤 입력 상태를 `null`로 비운다. 같은 파일을 다시 받을 수 있도록 그 키를 `client.state_keys`에도 선언한다.

`client.capabilities`에 `share` 또는 `keep_awake`를 선언한 client만 해당 `window.kaleidoscope.host` API를 쓴다. `host.can_share(file_id)`는 지원 여부를 돌려주고, `host.share(file_id, title)`의 결과는 `shared`, `cancelled`, `failed` 가운데 하나다. `host.keep_awake(enabled)`는 성공 여부를 돌려준다. 창이 숨겨지거나 닫히면 화면 켜짐 유지를 해제한다. 공유와 화면 켜짐 유지 API는 선언한 client 동작 안에서 부른다.

블록 세트 18과 client 4를 선언하고 `client.capabilities`에 `instructions`를 더하면 `host.instructions("app_authoring")`으로 지침 정본과 해시를 읽는다. `context_capture`는 `context.prepare({request_id,channel,attachments:{count,bytes}})`로 차분 글, 남은 첨부 한도 안의 그림과 ticket을 받는다. 같은 request_id는 commit 전까지 같은 결과를, commit 뒤에는 빈 글과 그림을 같은 ticket과 함께 돌려준다. commit 전에 첨부 수나 크기가 바뀌면 새 ID를 쓴다. 같은 창과 채널에 새 request_id를 준비하면 이전 ticket은 쓸 수 없다. 글과 그림을 전부 보냈을 때만 `context.commit(ticket)`을 호출한다. 그림의 bytes는 Uint8Array다.

`client.channels`에는 `chat.publish`가 보낼 채널 이름을 선언한다. `window.kaleidoscope.chat.publish(channel, envelope)`는 해당 채널에 snapshot, event, attachment 또는 error envelope를 보낸다.

```json
{"client":{"channels":["thread"],"actions":["send","cancel","attachment"]}}
```

client 4의 `files.pick_folder(permission)`은 선언한 client 동작 안에서 folder 범위 파일 권한의 폴더 선택 창을 열고, 고른 폴더 이름이나 취소 시 `null`을 돌려준다. `files.grant(permission)`은 현재 고른 폴더 이름 또는 `null`을 돌려주며, `files.on_grant(permission, listener)`는 바뀐 이름 또는 `null`을 알린다. 이 세 API는 앱 정의에 선언한 folder 범위 files 권한만 받는다. `requires.modules.client: 4`를 선언한다.

프로그램 실행(모듈 `process` 1판)은 permissions에 `{"module":"process","id":"run","label":"프로그램 실행"}`, `client.process_permissions`에 그 id를 선언하고 `requires.modules.process: 1`, client 3, 블록 세트 17 이상을 쓴다. `process.start({key,permission,spec,cwd_permission})`의 spec은 name, command, args, env이고 cwd_permission은 사용자가 고른 files 권한이다. 처음 실행하거나 명세가 바뀌면 쉘이 창 머리까지 덮는 표면으로 허용을 묻고, 취소하면 `{status:"cancelled"}`다. 앱은 이 허용을 대신 누를 수 없다. `attach({key})`로 같은 창의 실행과 checkpoint에 다시 붙는다(프레임을 다시 띄워도 프로세스는 이어진다). `onReady(listener)`가 출력 준비를 알리면 `read({handle,after,max_bytes})`로 읽고 `ack({handle,after,checkpoint})`로 소비 위치와 상태를 함께 저장한다. `write({handle,bytes,checkpoint})`는 입력과 상태를 함께 보내고, `close_input`은 입력을 닫고, `stop`은 자손까지 끝낸다. 출력은 한 번에 64KiB, 확인 안 된 출력이 8MiB면 프로그램 출력이 기다린다. 창을 닫거나 권한을 지우거나 쉘을 끄면 프로세스가 끝난다. 실행 권한은 프로그램에 폴더 격리를 주지 않는다. Windows에서는 실행할 때마다 시스템과 사용자 PATH를 다시 읽으므로, 앱이 설치한 프로그램을 쉘을 다시 켜지 않고 실행할 수 있다(쉘 v0.6.28). 모듈 `local_agent`는 쉘 v0.6.22에서 지웠고 선언하면 `APP_DEFINITION_REMOVED_LOCAL_AGENT_MODULE`로 거부된다.

```json
{"requires":{"blocks":17,"modules":{"client":3,"process":1}},"permissions":[{"module":"process","id":"run","label":"프로그램 실행"}],"client":{"process_permissions":["run"]}}
```

모듈 `process` 2판은 권한에 `command`(예: `{"module":"process","id":"convert","label":"변환","command":"ffmpeg"}`)를 선언하고 `requires.modules.process: 2`를 둔다. 쉘은 이 기기에서 앱과 권한과 프로그램과 환경 변수마다 처음 한 번만 허용을 묻고 인자가 달라도 다시 묻지 않는다. `spec.command`는 선언과 정확히 같아야 하며 다르면 `PROCESS_START_COMMAND_MISMATCH`로 거절한다. `command`는 앞뒤 공백과 제어 문자 없이 1~260자다. 생략하면 1판처럼 명세마다 묻는다. 이 계약은 해당 쉘 판이 배포된 뒤 사용한다.

블록 세트 18과 client 4를 선언하고 `process.start`에 `services:["tools"]`를 주면 `services.tools`로 현재 서버의 임시 도구 주소를 받는다(연결이 없으면 null). stop, 창 삭제, 서버 전환 시 주소는 폐기된다. `onServicesChanged`로 전환을 듣고 `attach`로 현재 서비스를 확인한다. `client.process_permissions`와 창 범위 저장을 선언한 앱은 `process.file_uri(blob_key)`로 그 창 저장 파일의 `file://` 주소를 받아 띄운 프로그램에 첨부를 파일로 넘길 수 있다. 그 창의 저장 파일만 가리키며 임의 경로를 열지 않는다(블록 세트 18, client 4). 받은 주소는 그대로 인자에 넣지 말고 앱이 OS 경로로 풀어 인자 배열의 한 칸으로 넘긴다. Windows에서는 pathname이 `/C:/...`이므로 앞의 `/`를 빼고 나머지 `/`를 `\\`로 바꾼다(설계 문서 6절).

```json
{"key":"worker","permission":"run","spec":{"name":"작업기","command":"worker","args":[],"env":{}},"cwd_permission":"work","services":["tools"]}
```

### 실시간 연결 (블록 세트 23, client 5, connection 3)

공동 편집 라이브러리처럼 WebSocket을 쓰는 앱은 코어가 대신 연 연결을 브라우저 WebSocket과 같은 모양으로 쓴다. 프레임의 직접 WebSocket은 막혀 있고, 실제 주소와 로그인 토큰은 코어만 쥔다. 연결은 디렉터가 기기에서 웹 로그인하는 `oauth` 연결만 되고, 서버 중계(`relay`) 연결은 `CONN_REALTIME_RELAY_UNSUPPORTED`로 거절된다.

- 선언: permissions에 `access: "readwrite"`인 connection 권한을 두고 그 id를 `client.realtime_permissions`에 넣는다. `requires.blocks: 23`, `requires.modules`에 `client: 5`, `connection: 3`을 쓴다. 읽기 권한이나 선언하지 않은 id는 올릴 때 거부된다.
- 생성자: `window.kaleidoscope.connection.webSocketConstructor(id)`가 WebSocket과 같은 모양의 생성자를 돌려준다. 주소는 `/`로 시작하는 경로나 가상 주소 `wss://kaleidoscope.invalid/경로`이고, 코어가 연결의 실제 주소에 붙이고 `Authorization: Bearer`를 핸드셰이크에 실어 연다. 라이브러리가 WebSocket 생성자를 받는 자리에 그대로 넣는다.
- 메시지: 문자열과 ArrayBuffer(또는 ArrayBufferView)를 보낸다. `binaryType`은 `arraybuffer`만 된다. 창마다 연결 4개, 메시지 하나와 송수신 대기 각각 8MiB, 대기 메시지 256개까지다.
- 로그인: 서버가 401이면 코어가 토큰을 한 번 갱신해 다시 열고, 그래도 거절되면 `CONN_REALTIME_LOGIN_REQUIRED`로 닫는다. 앱은 선언한 동작 안에서 `connection.login(id)`을 불러 로그인 창을 띄운다.
- 수명: 창이 숨겨지면 코어가 연결을 닫는다. `onLifecycle`에서 숨김에는 라이브러리 연결을 끊고 복귀에는 다시 연결한다. 프레임을 다시 띄우면 이전 세션의 연결은 모두 닫히고 새로 연다.
- 호출 예산(`data::call_budget`)은 원천의 HTTP 호출을 센다. 실시간 연결의 메시지는 세지 않고, 숨긴 창에서 연결을 닫는 것으로 대신 줄인다. 서버가 요청을 제한하면(429) 연결 이름별 대기 관문을 원천과 함께 쓴다.

```json
{"requires":{"blocks":23,"modules":{"assets":1,"client":5,"connection":3}},
 "permissions":[{"module":"connection","id":"live","label":"동시 편집","connection":"example","access":"readwrite"}],
 "client":{"runtime":"javascript","entry":{"id":"script","version":1},"realtime_permissions":["live"],"actions":["login"]}}
```

```js
const Socket = window.kaleidoscope.connection.webSocketConstructor("live");
let provider = connect();
function connect() { return new SomeProvider({ url: "wss://kaleidoscope.invalid/collab", WebSocketPolyfill: Socket }); }
window.kaleidoscope.onLifecycle(({ visible }) => {
  if (!visible && provider) { provider.destroy(); provider = null; }
  if (visible && !provider) provider = connect();
});
window.kaleidoscope.handle("login", () => window.kaleidoscope.connection.login("live"));
```

자세한 client 선언과 API는 이 카탈로그에 두고, 앱 제작 스킬은 이 절을 가리킨다. 저장 대화상자와 파일 수명, 공개 바이트의 조합은 리포의 client 예시를 참고한다.

## 앱 설정 트리와 창 제목 (19판)

블록 세트 19와 계약 29를 그리는 쉘이 나간 뒤 쓴다. 앱 정의 `requires.blocks`는 19다.

- `settings.ui`: 창 머리 톱니를 누르면 열리는 앱 설정 패널에 그릴 블록 트리다. 있으면 저장소의 `presentation: settings` 자동 폼 대신 이 트리를 그린다. 설정 패널 안에서 라벨이 있는 입력은 왼쪽 라벨, 오른쪽 컨트롤로 놓이고 끝선이 맞는다. 설정이 열린 동안 본문 블록과 그 원천은 쉬고 client는 계속 돈다.
- `settings.available`: 선택 바인딩이다. 생략하면 톱니가 보이고, 거짓이면 톱니를 숨기며 열린 설정을 닫는다. 화면 단계에 따라 톱니를 보일 때 client 출력에 묶는다.
- `window_title.title`, `window_title.meta`: 창 머리의 제목과 그 옆 보조 글 바인딩이다. 같은 앱의 창들을 다른 이름으로 구분할 때 쓴다. 좁으면 meta부터 말줄임된다. 생략하면 앱 이름이다.
- 설정 트리는 묶음 사이 `gap: large`, 묶음 안 `gap: small`의 `stack`으로 짓는다. 묶음 머리의 보조 글은 `text`의 `style: "meta"`다. 응답 중처럼 바꿀 수 없는 동안은 입력의 `disabled`로 잠근다.

```json
{
  "settings": {
    "available": { "client": "settings_available" },
    "ui": { "type": "stack", "direction": "column", "gap": "large", "children": [
      { "type": "stack", "direction": "column", "gap": "small", "children": [
        { "type": "select", "label": "모드", "value": { "state": "mode" }, "disabled": { "client": "busy" },
          "options": [{ "value": "auto", "label": "자동" }, { "value": "manual", "label": "수동" }], "on_change": { "set_state": "mode" } },
        { "type": "toggle", "label": "빠른 응답", "value": { "state": "fast" }, "disabled": { "client": "busy" }, "on_change": { "set_state": "fast" } }
      ] },
      { "type": "stack", "direction": "column", "gap": "small", "children": [
        { "type": "text", "value": "바꾸면 처음부터 다시 시작합니다", "style": "meta" },
        { "type": "stack", "direction": "row", "gap": "medium", "children": [
          { "type": "text", "value": "작업 폴더" },
          { "type": "button", "icon": "folder", "label": { "client": "folder_name" }, "variant": "default", "disabled": { "client": "busy" }, "on_click": { "client": "pick_folder" } }
        ] }
      ] }
    ] }
  },
  "window_title": { "title": { "client": "title" }, "meta": { "client": "folder_name" } }
}
```

## 다국어 문자열 (14판)

앱 정의의 `messages`는 언어별 문자열 사전이고, `locale.state`는 현재 언어 값이 든 `state` 키를 가리킨다. 화면 문자열 자리에 `{ "message": "키" }`를 쓰며 그 키는 각 언어 사전에 모두 있어야 한다. `locale.state`가 없는 상태 키를 가리키거나 키가 빠진 번역은 정의 검사를 통과하지 못한다. 동작의 `save_file.suggested_name`에는 `message` 바인딩을 쓸 수 있지만 코어 데이터 바인딩으로 수집하지 않는다.

19판부터 `repeat` 템플릿 안에서는 `{ "message": { "item": "label_key" } }`로 현재 항목이 든 문자열 키를 번역한다. 상태 코드, 분류, 명령처럼 자료는 식별자를 내고 화면이 번역하는 목록에 쓴다. 경로는 `{ "item": … }` 바인딩과 같고, 현재 언어에 사전이 없으면 기본 언어를 찾는다. repeat 밖에 두면 올릴 때 거부된다. 항목에 키가 없거나 문자열이 아니거나 사전에 없는 키면 빈 글로 가리지 않고 그 자리에 오류를 보인다(SHELL_MESSAGE_ITEM_KEY_MISSING, SHELL_MESSAGE_ITEM_KEY_NOT_STRING, SHELL_MESSAGE_KEY_NOT_FOUND).

```json
{ "type": "repeat", "items": { "state": "statuses" }, "key": "code",
  "template": { "type": "text", "value": { "message": { "item": "label_key" } } } }
```

```json
{
  "state": { "language": "ko" },
  "messages": { "ko": { "title": "일정" }, "en": { "title": "Schedule" } },
  "locale": { "state": "language" },
  "ui": { "type": "text", "value": { "message": "title" } }
}
```

`shortcuts`는 앱 정의의 단축키 배열이다. 각 항목은 물리 키 `code`, 정확히 일치할 `modifiers`와 `action`을 가진다. `requires.modules.client: 2`를 선언한다. `primary`는 Windows의 Ctrl 또는 macOS의 Cmd다. 입력이나 한글 조합 중, 다른 창이 앞에 있을 때는 실행하지 않으며 대화상자, 안내와 메뉴가 먼저 처리한다. `button_grid`와 같은 조합이면 앱 단축키가 우선한다.

```json
"shortcuts": [{ "code": "KeyN", "modifiers": [], "action": { "client": "add_item" } }]
```

- Client: `{ "client": "동작명", "args": 값 }`. 이벤트와 args는 동작 context에 전달한다.
- PickFiles: `{ "pick_files": { "accept": [{ "mime": "audio/*", "extensions": ["mp3", "wav"] }], "multiple": false, "client": "load" } }`.
- SaveFile: `{ "save_file": { "suggested_name": { "client": "filename" }, "mime": "video/webm", "client": "export" } }`.

pick_files와 save_file은 단독 동작으로 지정한다. 파일 핸들은 SDK files.read/write/close/abort로 다루며 파일 하나 최대 512MiB, 출력 총량은 1MiB다. `files.truncate(sink, size)`는 현재 창이 연 출력의 길이를 바꾼다. 이 동작을 지원하는 쉘이 배포된 뒤 쓴다. canvas와 timeline, 동적 단추 label/icon, color.disabled, input/select.label, 묶음 선택지는 블록 카탈로그를 따른다.
