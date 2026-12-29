---
title: '입력과 동작: input, select, slider, color 등'
description: ''
tags:
- catalog-shard
- kaleidoscope-blocks
source_path: 'catalogs/kaleidoscope-blocks/CATALOG.md/입력과 동작: input, select, slider,
  color 등'
id: pub_57a4644318d1
category: catalog
subcategory: common
updated_at: '2026-11-11T21:22:03.152Z'
---

# kaleidoscope-blocks: 입력과 동작 (input, select, slider, color, toggle, button, button_grid)

사용자가 값을 넣거나 무엇을 실행하는 4판, 9판, 11판, 18판 블록이다. 이벤트 자리(`on_change`, `on_submit`, `on_click`)에는 동작을 건다. 짧은 꼴 `{ "set_state": 키 }`는 이벤트 값(`$event`)을 그 상태 키에 쓰고, 목록 꼴 `[ ... ]`은 상태 쓰기, 원천 다시 받기(`refresh`), 연결 부르기(`call`), 저장소 쓰기(`set_storage`), 쉘 앱 열기(`shell.open`)와 바탕화면 바로가기 추가(`shell.add_shortcut`)를 순서대로 실행한다. 동작의 문법은 스킬 `kaleidoscope-app`의 「바인딩, 식, 동작」에 있다.

`input`, `select`, `toggle`의 `value`는 상태 또는 12판 클라이언트 출력 바인딩을 받는다. 값을 고치면 블록이 상태를 직접 바꾸지 않고 `on_change`가 돌아야 바뀐다. 보통 같은 키로 `{ "set_state": 키 }`를 건다.

## input (4판)

글 입력. 입력이 멈추고 0.3초 뒤와 포커스를 잃을 때 `on_change`가 돈다. 입력 중에는 상태가 바뀌어도 글을 덮지 않는다.

| 필드 | 값 | 뜻 |
|--|--|--|
| `value` | 상태 또는 client 바인딩 | 보일 값 |
| `label` | 바인딩 또는 평문 문자열(선택, 객체 바인딩은 16판) | 입력 이름 |
| `label_position` | `inline`(기본), `top`, `hidden`(선택, 21판) | 이름표 자리. `inline` 이름표 열은 `properties`의 이름표 열과 같은 폭이고, 블록 폭이 319px 이하면 `properties`와 함께 이름표를 위로 올린다(쉘 v0.6.38). `top`은 입력 위에 붙여 두고, `hidden`은 이름표를 그리지 않고 읽어 주기 이름으로만 쓴다(그래도 `label`은 준다). 쉘 v0.6.24에서는 `top`과 `columns`를 함께 쓰면 칸이 폭만큼 높아지며 v0.6.25에서 고친다 |
| `on_change` | 동작 | `$event`는 입력한 글(`number`면 숫자나 null) |
| `kind` | `text`(기본), `search`, `number`, `date`(35판), `time`(35판) | `search`는 앞에 돋보기, 글이 있으면 끝에 지우기 단추. `number`는 화살표 키로 `step`만큼 증감한다. 칸에 초점이 있는 동안 친 글(「1.」 같은 중간 글 포함)을 그대로 두고, 칸을 떠날 때와 Enter에서 숫자로 정리한다. 브라우저 기본 숫자 단추는 보이지 않는다 `date`는 값이 `"YYYY-MM-DD"`이고 칸 끝 단추로 월 달력을 연다(화살표는 하루와 일주일, PageUp/Down은 달, Shift+PageUp/Down은 해, Home/End, Enter로 고르고 Escape로 닫음). `time`은 값이 `"HH:mm"`(24시간)이고 칸을 누르거나 Alt+↓로 자정부터 `step` 간격 목록을 연다. 둘 다 앱 `locale`로 보이고 ISO와 사용자 언어 형식(「2026.12.3」, 「오후 3:30」, 「3:30 PM」)을 직접 칠 수 있다. 초점이 있는 동안 친 글은 그대로 두고, 칸을 떠날 때와 Enter에서 읽을 수 없거나 범위 밖이면 직전 값으로 돌아간다. 빈 값은 null. 브라우저 기본 날짜와 시간 UI는 쓰지 않는다 |
| `spin` | 참거짓(선택, 31판) | `kind: "number"`에서 참이면 칸 끝에 위아래 단추를 둔다. 누르고 있으면 계속 증감하고, 누르는 동안은 칸 글만 바뀌며 놓은 뒤 0.3초에 마지막 값으로 `on_change`가 한 번 돈다. `min`, `max`에서 멈추고 `step` 기본은 1이다. 단추는 Tab 순서에 들지 않는다 |
| `multiline` | 참거짓 | 한 줄로 시작해 글을 따라 자란다(최대 8줄). 높이가 정해진 세로 `stack`의 채우는 칸 바로 아래에 두면 칸 높이를 채우고 안에서 스크롤한다(37판, 「배치」의 stack) |
| `rows` | 1~20(선택, 11판) | 2 이상이면 지정한 줄 수의 여러 줄 입력을 그린다 |
| `max_rows` | 1~20(선택, 51판) | 자동으로 늘어나는 여러 줄 입력의 최대 줄 수. 생략하면 8줄이다. 그 뒤로는 입력칸 안에서 스크롤한다. `multiline`이 아니거나 `rows`가 2 이상인 고정 높이 입력에는 효과가 없다. 창을 채우는 `fill` 칸에 함께 주면 빈 상태부터 그 높이라 아래가 비니 같이 쓰지 않는다 |
| `columns` | 양의 정수(선택, 19판) | 편집 영역에 보일 문자 수. 지정하면 이 폭보다 줄지 않고, 생략하면 기존 폭이다 |
| `placeholder` | 바인딩 또는 평문 문자열(선택, 객체 바인딩은 16판) | 빈 칸에 보일 짧은 글 |
| `on_submit` | 동작(선택) | Enter(`multiline`은 Ctrl+Enter)에 돈다. 한글 조합 중의 Enter는 보내지 않는다 |
| `min`, `max`, `step` | 바인딩(선택, 14판) | 수치 입력의 최소, 최대와 증감 폭. `date`와 `time`이면 `min`, `max`는 값과 같은 ISO 문자열이고 범위 밖 날짜는 달력에서 잠긴다. `time`의 `step`은 분 단위 양의 정수(기본 30), `date`에는 `step`을 쓰지 않는다(35판) |
| `format` | `{ "kind": "decimal", "digits": 수 }`(선택, 14판) | 숫자의 소수 자릿수 표시 형식 |
| `commit` | `debounce`(기본), `blur`, `submit`(14판) | 입력을 바깥으로 확정할 시점 |
| `focus` | 바인딩(선택, 14판) | 값이 참이면 처음 그릴 때와 값이 바뀔 때 입력에 포커스를 요청한다. 다른 입력칸이 초점을 쥐고 있으면 처음 그릴 때는 빼앗지 않는다(처음 그릴 때는 쉘 0.6.27부터) |
| `on_cancel` | 동작(선택, 14판) | 편집 중 Escape로 취소할 때 실행한다 |
| `read_only` | 바인딩(선택, 25판) | 참이면 입력칸을 그 자리에 둔 채 편집만 막는다. 글은 고르고 복사할 수 있다. 바인딩은 `select.disabled`와 같다(state, client, item, parent_item, 리터럴과 expr은 거부). 참이 되면 확정하지 않은 초안은 버리고 바인딩 값을 보이며, 그 전에 확정한 편집은 순서대로 보낸다. 읽기 권한 문서나 연결이 잠시 끊긴 동안 편집기를 감추지 말고 이것으로 막는다 |
| `disabled` | 바인딩(선택, 48판, 쉘 v0.6.65) | 참이면 입력과 숫자 증감, 지우기, 날짜 시간 선택 등 부속 조작을 잠근다. 바인딩은 `select.disabled`와 같다. 지금 해당 없는 칸은 이것으로 잠그고, 계산 결과를 보이는 칸은 `read_only`로 둔다. `read_only` 칸은 48판 쉘부터 바탕과 테두리 없이 글로 보이고 숫자 증감과 지우기 단추가 사라지므로, 값이 빌 수 있는 칸에 쓰면 빈자리만 남는다 |
| `options` | 바인딩(선택, 33판) | `text`, `search` 한 줄 입력에 글로 거르는 선택지 목록을 붙인다. 문자열 또는 `{ "value": 문자열, "label": 문자열, "description": 문자열(선택) }` 배열. 친 글이 value나 label에 들어 있는 것만(대소문자 무시) 보이고, 설명은 가리킨 선택지 곁이나 아래에 보인다. 수백 개도 보이는 행만 그리며 키 입력마다 코어를 부르지 않는다. 고르면 `on_change`가 그 value로 돈다. 일치가 없으면 목록이 닫히고 친 글이 그대로 값이 된다 |
| `options_only` | 참거짓(선택, 33판) | 참이면 목록의 value만 확정한다. 목록 밖 글은 칸을 떠날 때와 Enter에서 직전 값으로 돌아가고, 일치가 없으면 「일치 없음」 한 줄을 보인다. `options` 없이 쓰거나 `multiline`과 함께 쓰면 거부된다 쉘 v0.6.70부터 칸에 꺾쇠가 보이고, 초점을 받거나 고른 직후에는 값 전체가 선택되어 새로 치면 바뀌며, 이름을 쳐서 Enter로 고르면 목록이 닫힌다. 쉘 v0.6.75부터 이름과 값이 다른 선택지는 칸에 이름이 보이고 `on_change`에는 값이 가며, 이름이나 값을 쳐도 칸을 떠날 때와 Enter에서 같은 값으로 확정되고, 지금 값과 같으면 다시 보내지 않는다 |

- 거르기 검색창은 `kind: "search"`로 `toolbar`의 `start`에 둔다. 거르기는 목록 쪽 식에서 `$state.키`로 한다.

```json
{ "type": "input", "kind": "search", "value": { "state": "q" }, "on_change": { "set_state": "q" }, "label": { "message": "search_label" }, "placeholder": { "message": "search_hint" } }
```

메모를 써서 보내는 입력:

```json
{ "type": "input", "multiline": true, "value": { "state": "draft" }, "on_change": { "set_state": "draft" }, "placeholder": "메모",
  "on_submit": [
    { "call": { "permission": "board", "method": "POST", "path": { "expr": "'/api/cards/' & $state.card & '/notes'" }, "body": { "expr": "{ \"text\": $state.draft }" } } },
    { "set_state": "draft", "value": "" },
    { "refresh": ["detail"] }
  ] }
```

여러 줄 입력은 `type: "textarea"` 별칭도 쓸 수 있다. `rows`를 쓰면 `requires.blocks`는 11 이상이어야 한다.

```json
{ "type": "input", "kind": "number", "value": { "state": "amount" }, "min": 0, "max": 10, "step": 0.25,
  "format": { "kind": "decimal", "digits": 2 }, "commit": "submit", "focus": { "state": "focus_signal" },
  "on_change": { "set_state": "amount" }, "on_cancel": [{ "set_state": "cancelled", "value": true }] }
```

위아래 단추가 있는 개수 입력(31판):

```json
{ "type": "input", "kind": "number", "spin": true, "label": "개수", "value": { "state": "count" }, "min": 1, "max": 99, "columns": 4,
  "on_change": { "set_state": "count" } }
```

목록에서 고르는 명령 칸(33판). 선택지는 원천에서 받고, 불러오는 동안 칸은 그대로이며 목록을 열면 뼈대 행이 보인다. 선택지 자료가 잘못되면 칸 아래에 `SHELL_INPUT_OPTIONS_*` 오류가 보인다:

```json
{ "type": "input", "label": "명령", "value": { "state": "cmd" }, "on_change": { "set_state": "cmd" }, "options_only": true,
  "options": { "expr": "$data.commands.items.{ 'value': id, 'label': name, 'description': help }" } }
```

조건이 맞을 때만 쓰는 칸(48판). 잠긴 동안에도 칸은 제자리에 있고 값은 보인다:

```json
{ "type": "input", "label": "제목", "value": { "state": "title" }, "on_change": { "set_state": "title" }, "disabled": { "state": "locked" } }
```

날짜와 시간(35판):

```json
{ "type": "input", "kind": "date", "label": "마감일", "value": { "state": "due" }, "min": "2026-01-01", "on_change": { "set_state": "due" } }
{ "type": "input", "kind": "time", "label": "시각", "value": { "state": "at" }, "step": 15, "on_change": { "set_state": "at" } }
```

## slider와 color (11판)

둘 다 `value`에 `{ "state": 키 }`를, `on_change`에 동작을 둔다. 선택한 숫자 또는 `#rrggbb` 색상이 `$event`가 된다. 둘 다 `toolbar`에도 놓을 수 있다. 끄는 동안 화면은 바로 따라오고 `on_change`는 0.1초에 한 번까지 돌며 놓으면 마지막 값으로 한 번 더 돈다. `on_change`에 `refresh`나 `call`을 걸면 끄는 동안 그만큼 부르니 값 쓰기만 걸고 호출은 따로 둔다.

- `slider`: `min`과 `max`는 유한한 수이며 `min < max`, 선택 필드 `step`은 0보다 큰 유한한 수다. 선택 필드 `label`은 평문 문자열 또는 바인딩이며, 객체 바인딩은 16판이다.
- `color`: 선택 필드 `label`은 평문 문자열 또는 바인딩이며, 객체 바인딩은 16판이다.
- 둘 다 `label_position`(`inline` 기본, `top`, `hidden`, 21판)으로 이름표 자리를 고른다. `slider`의 `show_value`(참거짓, 21판, 기본 참)가 거짓이면 값 숫자를 그리지 않는다. 재생 위치처럼 이름표와 숫자 없이 폭을 채우는 막대는 `label_position: "hidden"`, `show_value: false`로 두고 가로 `stack`의 `fill` 칸에 놓는다(그 칸의 `slider`와 `select`는 칸 폭을 채운다).

14판 `slider.value`는 Clock 스냅샷 `{ "position", "sampled_at", "rate", "running", "duration" }`도 받는다. `sampled_at`은 epoch 밀리초이며, 재생 중에는 위치를 시간에 따라 보간한다. `on_change`의 `$event`는 선택한 위치다.

```json
{ "type": "slider", "label": "크기", "value": { "state": "size" }, "on_change": { "set_state": "size" }, "min": 0, "max": 100, "step": 5 }
```

```json
{ "type": "color", "label": "색상", "value": { "state": "color" }, "on_change": { "set_state": "color" } }
```

## select (4판)

고르기. 고르면 `on_change`가 `$event`(고른 값)로 돈다.

| 필드 | 값 | 뜻 |
|--|--|--|
| `value` | 상태 또는 client 바인딩 | 고른 값 |
| `label` | 바인딩 또는 평문 문자열(선택, 객체 바인딩은 16판) | 선택 이름 |
| `label_position` | `inline`(기본), `top`, `hidden`(선택, 21판) | 이름표 자리. 뜻은 `input`과 같다 |
| `on_change` | 동작 | `$event`는 고른 값 |
| `options` | 바인딩 | 선택지 배열. 글(`"ko"`, 값과 이름이 같음)이나 `{ "value": 값, "label": 이름, "description": 설명(선택, 33판) }`. 설명은 메뉴에서 이름 아래 흐린 글로 보인다 |
| `style` | `dropdown`(기본), `segmented` | `segmented`는 선택지가 한 줄에 다 보인다(2~5개에 쓴다) |
| `placeholder` | 바인딩 또는 평문 문자열(선택, 객체 바인딩은 16판) | 고른 것이 없을 때 |
| `disabled` | 바인딩(선택, 18판) | 참이면 조작할 수 없다 |

```json
{ "type": "select", "style": "segmented", "value": { "state": "lang" }, "on_change": { "set_state": "lang" },
  "options": [ { "value": "ko", "label": "한국어" }, { "value": "en", "label": "영어" }, { "value": "both", "label": "둘 다" } ] }
```

선택지를 데이터에서: `"options": { "expr": "$distinct($data.cards.cards.status)" }`.

```json
{ "type": "select", "value": { "state": "choice" }, "on_change": { "set_state": "choice" }, "options": ["첫째"], "disabled": { "state": "locked" } }
```

## toggle (4판)

켜고 끄기. 바꾸면 `on_change`가 `$event`(참이나 거짓)로 돈다.

| 필드 | 값 | 뜻 |
|--|--|--|
| `value` | 상태 또는 client 바인딩 | 켜짐 여부 |
| `on_change` | 동작 | `$event`는 참거짓 |
| `label` | 바인딩 또는 평문 문자열(객체 바인딩은 16판) | 옆에 보일 이름 |
| `disabled` | 바인딩(선택, 18판) | 참이면 조작할 수 없다 |

```json
{ "type": "toggle", "label": "완료 숨기기", "value": { "state": "hide_done" }, "on_change": { "set_state": "hide_done" } }
```

```json
{ "type": "toggle", "label": "편집", "value": { "state": "enabled" }, "on_change": { "set_state": "enabled" }, "disabled": { "state": "locked" } }
```

## button (4판)

단추. 누르면 `on_click`이 돈다(`$event`는 null). 도는 동안 같은 단추를 다시 눌러도 돌지 않고 초점은 그 단추에 남는다. 0.25초를 넘기면 단추에 진행 표시가 보이고(보이면 최소 0.4초, 글자 단추는 폭을 그대로 둔다), 실패하면 창 아래에 그 단추 이름과 오류 한 줄이 보인다. 진행 표시는 쉘이 하므로 앱이 label이나 상태 플래그로 흉내 내지 않는다.

| 필드 | 값 | 뜻 |
|--|--|--|
| `label` | 바인딩 | 단추 글. `icon_only`면 쉘 툴팁과 읽어 주기에 쓴다 |
| `description` | 바인딩(선택, 28판) | 마우스를 올리고 잠시 뒤, 또는 키보드 초점이 가면 쉘 툴팁에 보이는 설명. `icon_only`면 이름 아래에 덜 띄는 글로 붙는다. 비어 있으면 글자 단추는 툴팁이 없다 |
| `on_click` | 동작 | |
| `icon` | 아이콘 이름 바인딩(선택) | 아래 목록에 있는 Lucide 이름만 |
| `icon_only` | 참거짓 | 아이콘만 보인다 |
| `variant` | `default`(기본), `primary`, `danger`, `ghost`, `chip`(14판 추가), `row`(42판), 또는 그 이름을 내는 바인딩(32판) | 단추의 쉘 변형. `primary`는 한 화면에 하나, `danger`는 되돌리기 어려운 동작에 쓴다. `row`는 줄 단추다(아래). 상태에 따라 강조를 바꿀 때는 `when` 두 갈래로 단추를 나누지 말고 바인딩으로 준다(갈래를 나누면 누른 단추가 바뀌며 초점을 잃는다). 바인딩 값이 모르는 이름이면 기본 모양으로 그린다 |
| `pressed` | 바인딩(선택, 14판) | 현재 눌려 선택된 상태인지 표시한다 |
| `confirm` | `{ "title": 글, "body": 바인딩, "ok": 글 }`(선택) | 확인 대화상자에서 확인했을 때만 돈다. `ok`가 없으면 `label` |
| `preview` | 읽기 전용 블록(선택, 19판) | `canvas` 또는 `image`만 받으며 단추 그림 칸에 놓인다. 안의 블록은 확대나 다시 받기 같은 조작부를 그리지 않는다 |
| `prefix` | 바인딩(선택, 19판) | 보조 색 라벨 |
| `disabled` | 바인딩(선택) | 참이면 누를 수 없다 |

- 아이콘 이름: arrow-down, arrow-left, arrow-right, arrow-up, arrow-up-down, bell, bookmark, calendar, check, chevron-down, chevron-left, chevron-right, chevron-up, circle-alert, circle-check, circle-x, clipboard-copy, clock, copy, download, ellipsis, external-link, eye, eye-off, file, file-text, film, filter, folder, folder-open, heart, history, house, image, image-play, info, link, list-filter, list-tree, lock, lock-open, log-in, log-out, maximize-2, message-square, minimize-2, minus, music, pause, pencil, play, plus, power, refresh-cw, rotate-ccw, save, search, send, settings, share, skip-back, skip-forward, square, star, sticker, tag, trash-2, triangle-alert, upload, user, users, video, x, zoom-in, zoom-out. `film`, `image-play`(움직이는 그림, GIF 첨부 등), `sticker`는 32판부터다. `scaling`, `rotate-cw-square`, `crop`, `grid-2x2`, `shrink`, `package`, `image-down`, `file-output`, `arrow-right-left`, `pipette`, `paint-bucket`, `blend`, `stamp`, `scan-text`, `qr-code`는 46판부터다. `scissors`, `flip-horizontal-2`, `gauge`, `repeat`, `list-video`, `music-2`, `images`, `timer`, `audio-lines`, `scissors-line-dashed`, `fast-forward`, `repeat-2`, `list-music`은 53판부터다. 이 이름들은 `list`의 `icon`과 `button`, `button_grid`가 받으며, 쓰려면 `requires.blocks`가 53 이상이다. 정본은 계약 `data::ICON_NAMES`다.
- 줄 단추(`variant: "row"`, 42판): 줄 자체가 결과이고 누르는 자리인 목록에 쓴다. 폭을 채우고 아이콘과 글을 앞으로 붙이며 글은 한 줄 말줄임이다. 쉴 때 테두리와 바탕이 없고 올리면 바탕이 깔린다. `copy_text`가 성공한 1.5초 동안 줄 전체가 선택 색이고 체크는 강조 색이다. 묶을 때는 `gap: none`인 세로 `stack`에 둔다. `icon_only`나 `preview`와 함께 쓰면 거부된다(APP_BUTTON_ROW_ICON_ONLY, APP_BUTTON_ROW_PREVIEW). 판이 낮으면 APP_BUTTON_ROW_VERSION_LOW다. `button_grid` 항목에는 쓸 수 없다. 입력 값을 복사하는 줄은 `repeat`의 `{ "item": 필드 }` 대신 단추를 따로 적고 `{ "expr": 식 }`으로 읽는다. `repeat` 항목 값은 입력 직후 누르면 옛 값이다.
- 툴팁(쉘 v0.6.30): 올림 0.5초 뒤, 하나가 뜬 뒤 0.3초 안에 옆 단추로 옮기면 바로, 키보드 초점이면 바로 뜬다. 단추와 툴팁 둘 다를 벗어나거나 Escape, 누름, 초점 잃음에 닫힌다. 비활성 단추에도 올리면 뜬다. 설명은 그 단추가 무엇을 하는지 한 문장으로 쓰고, `label`을 되풀이하지 않는다.
- 연결을 부르는 단추는 응답 본문을 쓰지 않으므로 뒤에 `refresh`를 둔다.
- 글을 클립보드에 넣는 단추는 `on_click`에 `{ "copy_text": 바인딩 }`을 단독으로 건다(18판, 쉘 v0.6.19). 아이콘이 있는 단추에서만 받고, 성공하면 아이콘이 1.5초 체크로 바뀐다. 값이 비었거나 글이 아니거나 클립보드가 거부하면 창 아래 알림이 뜬다(SHELL_COPY_TEXT_EMPTY, SHELL_COPY_TEXT_NOT_TEXT, SHELL_COPY_TEXT_WRITE_FAILED).
- 주소를 기본 브라우저로 여는 동작은 `{ "open_url": 바인딩 }`을 단독으로 건다(36판). 단추, 단축키, `item_menu`(`{"open_url":{"item":"필드"}}`)에서 쓴다. 공개 HTTPS 주소만 열고 `localhost`, `*.localhost`, 루프백, 사설, 링크 로컬 IP 주소는 막는다. 값이 글이 아니거나 비었거나 막힌 주소면 창 아래 알림이 뜬다(SHELL_OPEN_URL_NOT_TEXT, SHELL_OPEN_URL_EMPTY, SHELL_APP_LINK_INVALID, SHELL_APP_LINK_NOT_HTTPS, SHELL_APP_LINK_PRIVATE_HOST). `requires.blocks`가 낮으면 올릴 때 APP_OPEN_URL_VERSION_REQUIRED로 거부된다.
- 설치된 앱을 여는 동작은 `{ "shell.open": { "app_id": 바인딩 } }`, 지금 활성 데스크톱의 바탕화면 아이콘 격자에 바로가기를 더하는 동작은 `{ "shell.add_shortcut": { "app_id": 바인딩 } }`이다(`requires.modules.shell: 1`). `shell.open`은 지정한 `app_id`(문자열)의 설치된 앱을 지금 활성 데스크톱에 새로 열거나 이미 열린 창으로 포커스를 옮기고, `shell.add_shortcut`은 활성 데스크톱의 아이콘 격자에 그 앱 바로가기를 추가한다. 읽기 전용 쉘 상태 `$shell.desktop_shortcut_app_ids`(지금 활성 데스크톱에 바로가기가 있는 앱 id 배열)로 이미 바탕화면에 있는지 확인해 단추를 비활성화하거나 글과 아이콘을 바꿀 수 있다(예: `$state.selected in $shell.desktop_shortcut_app_ids` 또는 `not_in` 조건 `$not($state.selected in $shell.desktop_shortcut_app_ids)`).

```json
{ "type": "button", "label": "링크 복사", "icon": "link", "variant": "ghost", "on_click": { "copy_text": { "state": "link" } } }
```

```json
{ "type": "button", "label": "열기", "icon": "external-link", "on_click": [{ "shell.open": { "app_id": { "state": "selected" } } }] }
{ "type": "button",
  "label": { "expr": "$state.selected in $shell.desktop_shortcut_app_ids ? '바탕화면에 있음' : '바탕화면에 추가'" },
  "icon": { "expr": "$state.selected in $shell.desktop_shortcut_app_ids ? 'check' : 'plus'" },
  "disabled": { "expr": "$state.selected in $shell.desktop_shortcut_app_ids" },
  "on_click": [{ "shell.add_shortcut": { "app_id": { "state": "selected" } } }] }
```

```json
{ "type": "button", "label": "완료로", "icon": "check", "variant": "primary",
  "disabled": { "expr": "$state.card = null or $data.detail.status = 'done'" },
  "confirm": { "title": "완료로 바꿀까요?", "body": { "expr": "$data.detail.title" }, "ok": "바꾸기" },
  "on_click": [
    { "call": { "permission": "board", "method": "PATCH", "path": { "expr": "'/api/cards/' & $encodeUrlComponent($state.card)" }, "body": { "expr": "{ \"status\": 'done' }" } } },
    { "refresh": ["cards", "detail"] }
  ] }
```

`chip` 변형은 `pressed` 상태를 함께 표시할 수 있다.

```json
{ "type": "button", "label": "재생 상태", "variant": "chip", "pressed": { "expr": "$state.clock.running" }, "on_click": [{ "set_state": "clock", "value": { "expr": "$merge([$state.clock, {'running': $not($state.clock.running)}])" } }] }
```

## button_grid (9판, 별칭 keypad)

키보드 단축키가 연결된 단추 격자. 계산기, 다이얼 패드, 단축 명령판에 쓴다. 텍스트 입력창에 포커스가 없을 때 창 안에서 단축키를 누르면 해당 단추가 눌린다.

| 필드 | 값 | 뜻 |
|--|--|--|
| `columns` | 1~8 | 격자 열 수 |
| `buttons` | 단추 배열 | `ButtonGridItem`(`KeypadButton`) 배열(비어 있으면 안 됨) |
| `on_press` | 동작 | 단추를 누르거나 단축키를 쳤을 때 돈다(`$event`는 `key`, `$item`은 단추 객체 전체) |

`ButtonGridItem`: `key`(필수, 겹치지 않음), `label`(필수), `sublabel`(선택), `icon`(선택, Lucide 아이콘 이름), `variant`(`default`, `secondary`, `primary`, `danger`, `ghost`), `span`(1~`columns`, 가로로 차지할 칸 수), `disabled`(바인딩, 선택), `shortcut`(선택, 키보드 단축키 문자열. 단추끼리 겹치지 않아야 함).

```json
{ "type": "button_grid", "columns": 4, "on_press": [{ "set_state": "calc", "value": { "expr": "..." } }],
  "buttons": [
    { "key": "clear", "label": "C", "variant": "danger", "shortcut": "Escape" },
    { "key": "7", "label": "7", "shortcut": "7" },
    { "key": "0", "label": "0", "span": 2, "shortcut": "0" },
    { "key": "=", "label": "=", "variant": "primary", "shortcut": "Enter" }
  ] }
```

## 12판 입력 및 동작 확장

- `input.value`, `select.value`, `toggle.value`는 바인딩이며 12판부터 클라이언트 출력도 연결한다. 수정은 on_change 동작으로 전달한다.
- `button.label`과 `button.icon`은 바인딩이다. 문자열 상수는 그대로 호환하며 클라이언트 출력으로 재생/정지 글과 아이콘을 바꿀 수 있다.
- `color.disabled`는 선택 바인딩이다.
- `input.label`, `select.label`은 선택 문자열이며 입력과 고르기의 이름을 표시한다.
- `select.options`는 일반 `SelectOption` 배열 외에 `SelectGroup { name, options }` 배열도 받는다. 묶음에는 그룹 이름과 선택지를 넣고 같은 value를 중복하지 않는다.
- 고른 값 옆의 묶음 이름은 다른 묶음에도 같은 label이 있어 헷갈릴 때만 보인다. 드롭다운 단추와 `segmented` 단추가 같고, 자리가 모자라면 묶음 이름이 먼저 말줄임된다. 겹치는 이름을 가르려고 label에 묶음 이름을 덧붙이지 않는다.

```json
{ "type": "button", "label": { "client": "play_label" }, "icon": { "client": "play_icon" }, "on_click": { "client": "toggle_play" } }
```

```json
{ "type": "select", "label": "종류", "value": { "state": "choice" }, "options": [{ "name": "기본", "options": [{ "value": "a", "label": "항목" }] }], "on_change": { "set_state": "choice" } }
```

