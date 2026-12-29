---
title: '배치: split, stack, tabs, toolbar, section'
description: ''
tags:
- catalog-shard
- kaleidoscope-blocks
source_path: 'catalogs/kaleidoscope-blocks/CATALOG.md/배치: split, stack, tabs, toolbar,
  section'
id: pub_723f7bd7fe41
category: catalog
subcategory: common
updated_at: '2026-11-24T08:50:05.857Z'
---

# kaleidoscope-blocks: 배치 (split, stack, tabs, toolbar, section)

다른 블록을 담는 블록이다. 담긴 블록의 바인딩과 동작 자리는 앱 정의 JSON의 경로 그대로 이어진다(예: `/ui/children/1/items`, `/ui/tabs/0/child`, `/ui/start/0`, `/ui/child`). 공통 규칙과 판은 이 카탈로그의 루트 본문에 있다.

## split (1판)

자식 블록을 좌우나 위아래로 나란히 놓는다. 경계를 끌어 크기를 바꿀 수 있고(저장하지 않는다) 첫 칸은 접을 수 있다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `direction` | `row`, `column` | `row`는 좌우, `column`은 위아래 |
| `sizes` | 수 배열(선택) | 자식마다의 상대 크기. 없으면 똑같이 나눈다. 개수는 `children`과 같고 모두 0보다 크다 |
| `column_below` | 양의 정수(선택, 27판) | `row` 분할에만 쓴다. 이 분할이 받은 자기 폭(창 폭이 아님)이 이 값(CSS px)보다 작으면 칸을 위아래로 쌓는다 |
| `children` | 블록 배열 | 둘 이상 |

- 쓰는 곳: 목록과 상세, 트리와 편집기처럼 두 영역을 함께 보며 폭을 바꾸고 싶을 때. 끌어서 조절할 필요가 없는 쌓기는 `stack`이다.

```json
{ "type": "split", "direction": "row", "sizes": [35, 65], "children": [
  { "type": "list", "items": { "expr": "..." }, "selected": { "state": "item" }, "on_select": { "set_state": "item" } },
  { "type": "properties", "fields": [ { "label": "이름", "value": { "expr": "$data.detail.name" } } ] }
] }
```

## stack (4판)

자식을 한 줄로 쌓는다. `fill`번째 자식이 남은 자리를 모두 차지하며 넘치면 그 칸 안에서 스크롤한다. 앞 칸이 길면 채우는 칸이 먼저 0까지 줄어드므로 길어질 수 있는 목록과 문서를 `fill`로 둔다. `place: "center"`는 `fill`을 무시한다.

`fill`을 생략하면 마지막 자식이 채운다. 다만 쉘 v0.6.25부터는 마지막 자식이 쌓는 방향으로 크기가 정해진 조작이면 채우는 칸 없이 모두 제 크기를 갖는다. 세로에서는 단추, 한 줄 입력, 고르기, 켜기, 슬라이더, 색, 도구 막대이고, 가로에서는 단추, 켜기, 색이다(가로의 한 줄 입력, 고르기, 슬라이더는 채우는 칸에서 폭을 채운다). 이것들만 담은 스택(결정 단추 줄)도 같고, `when`과 `anchor`는 감싼 자식으로 본다. 세로 스택이 넘치면 창 몸통이 스크롤해 마지막 줄까지 내려 볼 수 있다. 여러 줄 입력은 `multiline`이 참이거나 `rows`가 2 이상인 입력이며 계속 채울 수 있다. v0.6.24까지는 조작 블록도 마지막 자식이면 채우는 칸이 되어, 앞 칸이 넘치면 0으로 접혀 보이지 않았다.

- `scroll_reset`(바인딩, 50판): 값이 바뀌면 가장 가까운 세로 스크롤을 처음으로 돌린다. 처음 그릴 때는 움직이지 않는다. 좁은 창에서 도구를 바꾸면 처음으로 돌아오게 할 때 쓴다.
- 채우는 칸의 여러 줄 입력(37판, 쉘 v0.6.38): 높이가 정해진 세로 쌓기(창, 분할 칸, 탭, 구역 바로 아래)에서 채우는 칸 바로 아래의 여러 줄 `input`은 칸 높이를 채우고, 글이 넘치면 그 안에서 스크롤한다. `rows`는 최소 줄 수다. 답글 쓰기처럼 두 글칸이 남는 높이를 나눠 가지려면 두 칸을 `fill` 목록에 넣는다. 높이가 내용으로 정해지는 자리(대화상자, 높이가 정해지지 않은 중첩 쌓기, 가로 쌓기)의 여러 줄 입력은 지금처럼 8줄까지 자란다.
- 결정 줄 고정(쉘 v0.6.38): 높이가 정해진 세로 쌓기에 `fill`을 적었으면, 마지막 채우는 칸 뒤에 이어지는 조작 줄(위의 크기가 정해진 조작과 그것만 담은 단추 줄)은 내용이 넘쳐도 칸 바닥에 남고 그 위만 스크롤한다. 채우는 칸이 최소 높이에 닿은 뒤에도 첨부처럼 높이가 정해진 내용이 남으면 그 부분이 스크롤된다. 내용이 짧아도 채우는 칸은 결정 줄 바로 위까지 채우고 그 사이에 빈 자리를 남기지 않는다(쉘 v0.6.87). `fill`이 없는 쌓기는 위 설명대로 창 몸통이 스크롤한다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `direction` | `row`, `column` | 쌓는 방향 |
| `gap` | `none`, `small`, `medium`(기본), `large` | 자식 사이 간격(쉘 토큰) |
| `fill` | 정수 또는 정수 목록(선택, 목록은 37판) | 남은 자리를 차지할 자식의 순서(0부터). 목록(예: `[1, 2]`)이면 그 칸들이 남은 높이(가로면 폭)를 똑같이 나눈다. 빈 목록, 범위 밖 번호, 중복은 올릴 때 거부된다(APP_STACK_FILL_EMPTY, APP_STACK_FILL_INDEX_OUT_OF_RANGE, APP_STACK_FILL_DUPLICATE, 판이 낮으면 APP_STACK_FILL_VERSION_LOW) |
| `wrap` | 참거짓(선택, 14판) | `row`에서 자식이 한 줄에 들어가지 않으면 다음 줄로 보낸다 |
| `place` | `center`(선택, 18판) | 자식 묶음을 창 가운데에 쉘이 정한 폭의 세로 기둥으로 놓고 넘치면 그 안에서 스크롤한다 |
| `align` | `start`, `center`, `end`, `baseline`(선택, 19판) | 교차축 정렬. 생략하면 늘이기다. `row`에서 글 기준선을 맞추려면 `baseline`을 쓴다. `place: "center"`와 함께 쓰면 가운데 배치가 우선한다 |
| `children` | 블록 배열 | 하나 이상 |

- 위에 도구 막대, 아래에 채우는 목록이 가장 흔한 꼴이다. 이때 `gap`은 `none`이다(도구 막대가 아래 구분선을 가진다).

```json
{ "type": "stack", "direction": "column", "gap": "none", "children": [
  { "type": "toolbar", "start": [ { "type": "input", "kind": "search", "value": { "state": "q" }, "on_change": { "set_state": "q" }, "placeholder": "찾기" } ] },
  { "type": "list", "items": { "expr": "..." } }
] }
```

18판의 `place: "center"`는 쉘이 정한 폭을 쓰므로 앱이 별도 폭을 지정하지 않는다.

`fill`을 명시한 세로 `stack`을 다른 `stack`의 채움 칸에 넣으면(넓은 창, 좁은 창, 스마트폰 배치를 `when`으로 나눠 한 채움 칸에 묶을 때) 그 칸 높이를 최소로 받는다(쉘 v0.6.26). 안쪽 `fill` 칸은 쉘이 정한 최소 높이를 가지며 남는 높이를 채우고 넘치면 그 칸이 스크롤한다. 고정 형제와 최소 높이를 합쳐 칸보다 크면 안쪽 `stack`이 늘어나고 바깥 채움 칸이 스크롤한다. 위의 고정 칸(도구 막대 등)은 그대로 남는다. `fill`을 생략한 중첩 `stack`은 자연 높이다.

폭으로 배치를 바꿔 끼울 때는 안쪽 `stack`의 `fill`을 첫 폭 조건 `when`에 둔다. `fill`이 `min_width`나 `max_width`를 가진 `when`을 가리키면, 바로 이어진 폭 조건 `when`들도 함께 채움 칸이 되어 지금 보이는 배치가 남은 높이를 채운다(블록 세트 24 이후 쉘, kaleidoscope #255). 보이지 않는 `when` 칸은 자리를 차지하지 않는다. 폭 조건 없는 `when`이나 다른 블록에서 이 묶음이 끊기고, 값 조건만 있는 `when`을 가리키는 `fill`은 그 칸 하나만 채운다. 예: `{"type":"stack","fill":0,"children":[{"type":"when","min_width":1200,"child":{"type":"split","direction":"row",...}},{"type":"when","max_width":1199,"child":{"type":"split","direction":"column",...}}]}`. `fill`을 빠뜨리면 분할이 창 높이 대신 내용 높이로 늘어나 표가 창을 넘는다.

```json
{ "type": "stack", "direction": "column", "gap": "large", "place": "center", "children": [{ "type": "text", "value": "내용" }] }
```

`column_below`로 좁아져 쌓인 동안은 분할 전체가 세로로 스크롤하고, 크기 조절 손잡이는 숨기며 둘째 칸부터 위에 구분선이 놓인다. 입력과 단추만 있는 칸과 지도를 직접 또는 구역 안에 바로 놓은 칸은 내용 높이를 유지한다. 이 수정이 포함된 쉘부터 목록, 표, 트리, 피드, 코드, 문서, 대화, 캔버스, 차트, 시간축, 안쪽 분할처럼 채워지는 칸은 `sizes` 비율에 따라 높이를 받고 그 안에서 스크롤한다. 이전 쉘에서는 쌓인 칸에 `sizes`를 적용하지 않는다. 넓어지면 `sizes` 초기값으로 좌우에 다시 놓이고 칸 안의 입력과 상태는 그대로다. 넓은 창과 좁은 창 배치를 `when` 두 갈래에 같은 분할로 두 번 적지 않는다.

```json
{ "type": "split", "direction": "row", "column_below": 700, "sizes": [22, 43, 35], "children": [
  { "type": "list", "items": { "expr": "..." } },
  { "type": "list", "items": { "expr": "..." } },
  { "type": "section", "title": "고른 것", "child": { "type": "text", "value": { "state": "picked" } } }
] }
```

## tabs (4판)

탭을 두고 고른 탭의 자식만 그린다. 탭 목록과 패널에는 좌우 여백이 있다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `tabs` | `[{ "label": 바인딩 또는 평문 문자열, "child": 블록 }]` | 하나 이상. 객체 바인딩은 16판 |
| `selected` | `{ "state": 키 }`(선택) | 고른 탭의 순서(0부터)를 창 상태에서 읽는다 |
| `on_change` | `{ "set_state": 키 }`(선택) | 탭을 바꾸면 순서를 쓴다 |
| `header` | 참거짓(기본 참, 15판) | 거짓이면 탭 줄 없이 고른 탭의 내용만 보인다. 같은 상태 키를 쓰는 다른 `tabs`에 맞춰 내용만 바꿀 때 쓴다 |
| `keep_mounted` | 참거짓(기본 거짓, 15판) | 참이면 한 번 방문한 탭을 숨겨 둔 채 살려 둔다. 펼침, 글, 커서, 저장 대기분이 남는다. 처음 방문 전에는 그리지 않고 안 보는 탭은 쉰다 |
| `collapsible` | 참거짓(기본 거짓, 15판) | 접을 수 있는 분할 칸의 tabs가 접기 단추를 맡는다. 탭 띠 끝에 접기, 접으면 레일에 펼치기를 둔다. 안쪽 블록의 접기 단추는 빠진다. `header: false`와 함께 쓰지 못한다 |

- `selected`와 `on_change`를 함께 주면 창을 다시 열거나 다른 PC에서 열어도 그 탭이다. 없으면 쉘이 들고 저장하지 않는다. 상태 기본값은 `0`이다.
- 키보드: 좌우 화살표가 초점을 옮기며 바로 그 탭을 고르고(`on_change`도 돈다), Home과 End는 처음과 끝 탭이다(쉘 v0.6.30).
- 탭이 줄에 다 들어가지 않으면 들어가는 탭만 보이고, 줄 끝 「탭 더 보기」 단추의 메뉴에서 나머지를 고른다. 고른 탭은 늘 줄에 보이며, 그것도 모자라면 고른 탭 이름만 말줄임으로 줄어든다(쉘 v0.6.30). 탭은 같은 층위의 보기 2~7개에 쓴다(앱 디자인 지침 6절).

```json
{ "type": "tabs", "selected": { "state": "tab" }, "on_change": { "set_state": "tab" }, "tabs": [
  { "label": "목록", "child": { "type": "list", "items": { "expr": "..." } } },
  { "label": "로그", "child": { "type": "code", "value": { "expr": "$data.log" }, "follow": true } }
] }
```

## toolbar (4판)

한 줄의 컨트롤을 앞(`start`)과 끝(`end`)으로 나눠 놓는다. 높이, 여백, 아래 구분선은 쉘이 정한다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `start` | 블록 배열 | 앞쪽. `input`, `select`, `toggle`, `button`, `text`만 |
| `end` | 블록 배열(선택) | 끝쪽. 같은 제한 |

- `input`은 남은 폭을 차지하고 좁으면 최소 폭까지 줄어든다. 도구 막대 높이 고정 변경([PR #277](https://github.com/eiaserinnys/kaleidoscope/pull/277))이 들어간 쉘에서는 높이를 쉘의 한 값으로 고정하고, 한 줄에 다 들어가지 않는 조작은 막대 안에서 가로로 스크롤한다. 이전 쉘에서는 좁을 때 줄이 바뀐다.
- 여러 줄 입력이나 이름표가 있는 입력은 도구 막대 밖의 아래 양식에 둔다.
- `when`은 막대의 `start`나 `end` 안에 둘 수 없다. 조건에 따라 막대를 보이려면 `when`으로 도구 막대 전체를 감싼다.
- 한 줄의 단추는 같은 모양으로 둔다(글 단추와 아이콘만 단추를 섞지 않는다). 강조 단추(`primary`)는 한 화면에 하나다.
- 막대 안 `text`는 지금 개수나 상태 같은 짧은 글에 쓰고 `style: "meta"`로 덜 띄게 한다.

```json
{ "type": "toolbar",
  "start": [ { "type": "input", "kind": "search", "value": { "state": "q" }, "on_change": { "set_state": "q" }, "placeholder": "카드 찾기" } ],
  "end": [
    { "type": "select", "style": "segmented", "value": { "state": "status" }, "on_change": { "set_state": "status" }, "options": [ { "value": "all", "label": "전체" }, { "value": "done", "label": "완료" } ] },
    { "type": "button", "label": "다시 받기", "icon": "refresh-cw", "icon_only": true, "variant": "ghost", "on_click": [ { "refresh": [] } ] }
  ] }
```

## section (4판)

제목이 있는 구역. 상세 화면을 몇 덩이로 나눌 때 쓴다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `title` | 바인딩 | 제목 |
| `meta` | 바인딩(선택) | 제목 옆에 작게 보일 부가 정보(개수 등) |
| `collapsible` | 참거짓(기본 거짓) | 머리를 눌러 접고 편다(저장하지 않는다) |
| `collapsed` | 참거짓(기본 거짓) | 처음에 접힌 채로 |
| `actions` | 블록 배열(선택, 14판) | 제목 줄에 동작 블록을 놓는다 |
| `menu` | `[{label, on_select, danger?, confirm?}]`(선택, 1~4개, 60판) | 머리 우클릭 메뉴. 접기 단추에서 Shift+F10으로도 연다. 앱 항목 뒤에 쉘 기본 「제목 복사」가 붙는다. 동작의 `$item`은 구역을 둘러싼 `repeat` 항목, `$event`는 null이다 |
| `editing` | 바인딩(선택, 60판) | 참이고 `on_edit`이 있으면 제목 자리가 글칸이 된다 |
| `on_edit` | 동작(선택, 60판) | 제목 글칸을 Enter로 확정하면 돈다. `$event`는 앞뒤 공백을 뺀 새 이름이다 |
| `on_edit_cancel` | 동작(선택, 60판) | Escape를 누르거나 빈 글, 같은 글로 확정하면 돈다 |
| `child` | 블록 | 하나 |

머리는 값이 준비된 제목과 `meta`만 그린다. 불러오는 중, 실패, 로그인 표시는 본문 블록이 맡는다(쉘 v0.6.9부터). 값이 null이면 그 글을 그리지 않고, 둘 다 없으면 머리가 자리를 차지하지 않는다. `meta`는 한 줄로 유지되고 자리가 모자라면 제목 다음 줄로 내려간다.

- 여러 구역은 `stack`(`column`) 안에 늘어놓는다.
- 구역 이름 바꾸기(60판): 메뉴의 「이름 바꾸기」 같은 동작에서 그 구역의 `editing`을 참으로 만들면, 머리 높이 그대로 제목 자리가 글 전체가 골라진 글칸이 된다. 확정 뒤 규칙은 데이터 `tree`의 바로 입력과 같다. 받아들이면 제목 값을 바꾸는 같은 갱신에서 `editing`을 끄고, 받아들이지 않으면 값을 그대로 둔 채 끈다(쉘이 원래 이름으로 돌린다). 확정과 취소 뒤 초점은 접기 단추로 돌아온다. `repeat`의 key가 이름이면 이름이 바뀔 때 구역이 새로 그려지니, 옛 이름 구역이 빠지고 새 이름 구역이 들어오는 것을 한 갱신으로 보낸다.
- 접힌 구역의 `actions` 단추를 누르면 구역을 먼저 펼치고 단추 동작을 실행한다(쉘 v0.6.97). 머리 우클릭 메뉴는 펼치지 않는다.
- `menu`, `editing`, `on_edit`, `on_edit_cancel`을 쓰는 앱은 `requires.blocks` 60 이상을 선언하며, 낮으면 `APP_SECTION_EDIT_MENU_VERSION_LOW`로 거부된다.

```json
{ "type": "section", "title": "확인 항목", "meta": { "expr": "$string($count($data.detail.items)) & '개'" }, "collapsible": true,
  "child": { "type": "list", "items": { "expr": "$data.detail.items.{ \"key\": $string(id), \"title\": title, \"badges\": [state] }" } } }
```

```json
{ "type": "repeat", "key": "key", "layout": "column",
  "items": { "expr": "[{ \"key\": \"a\", \"name\": \"첫 묶음\" }, { \"key\": \"b\", \"name\": \"둘째 묶음\" }].{ \"key\": key, \"name\": name, \"editing\": key = $state.renaming }" },
  "template": { "type": "section", "title": { "item": "name" }, "collapsible": true, "editing": { "item": "editing" },
    "menu": [{ "label": "이름 바꾸기", "on_select": [{ "set_state": "renaming", "value": { "expr": "$item.key" } }] }],
    "on_edit": [{ "set_state": "renamed", "value": { "expr": "$event" } }, { "set_state": "renaming", "value": null }],
    "on_edit_cancel": [{ "set_state": "renaming", "value": null }],
    "child": { "type": "text", "value": "내용" } } }
```

## 조건부 표시와 안내 (14판)

### when

`value`가 있으면 참이어야 하고, `min_width`와 `max_width`가 있으면 창 본문 너비가 각각 그 값 이상·이하여야 한다. 지정한 조건은 모두 만족해야 `child`를 표시한다. `min_width`와 `max_width`는 CSS px 단위의 `u32`이며 블록 세트 19판 필드다. `value`는 생략할 수 있지만 셋 가운데 하나 이상은 지정해야 하며, 모두 빠지면 `APP_DEFINITION_WHEN_CONDITION_MISSING` 검사 오류가 난다. `value`만 쓰는 옛 정의의 wire는 바뀌지 않는다. 블록 세트 68(미출시)의 `width_scope: "container"`는 `chat.input_header` 안에서 해당 입력창 위 영역의 폭을 잰다. 그 밖에서는 창 본문 폭을 쓰며, 생략한 기존 앱의 기준도 창 본문 폭이다. `container` 기준 폭은 소수점을 버리므로 이웃한 정수 조건 사이에 빈 구간이 생기지 않는다.

```json
{ "type": "when", "value": { "state": "show_details" }, "child": { "type": "text", "value": "상세 내용" } }
```

### dialog

`open`이 참이면 제목과 자식을 대화상자로 보인다. `on_confirm`이 있으면 확인 단추가 그 동작을 부르고, 취소 단추와 Escape·바깥 누름은 `on_close`를 부른다. `on_confirm`이 없으면 `close_label` 단추 하나만 보이며, 누르면 `on_close`를 부른다. 이때 `cancel_label`은 쓰지 않는다.

크기는 쉘이 정한다. 확인과 짧은 입력 대화상자는 내용에 맞는 크기로 창 가운데에 열린다. 안에 격자 목록(`list`의 `layout: grid`)이나 표가 든 대화상자는 고르기 크기로 열린다(쉘 v0.6.33): 창 가장자리에서 사방 조금만 남기고 창을 채우며, 제목과 단추는 제자리이고 본문만 스크롤된다. 결과 수가 바뀌어도 크기와 찾기 칸 자리가 그대로이고, 격자는 넓은 창이면 칸 수가 늘어난다. 처음 초점은 첫 입력칸, 입력이 없으면 취소(안전한 단추)다.

| 필드 | 값 | 뜻 |
|---|---|---|
| `open` | 바인딩 | 열림 여부 |
| `title` | 바인딩 | 제목 |
| `close_label`, `cancel_label` | 바인딩 또는 평문 문자열(선택, 객체 바인딩은 16판) | 닫기와 취소 단추의 글자 |
| `child` | 블록 | 대화상자 안의 내용 |
| `on_confirm` | 동작(선택, 19판) | 확인 단추를 누르면 실행한다 |
| `danger` | 참거짓(선택, 19판) | 확인 단추를 위험색으로 보인다 |
| `on_close` | 동작 | 닫힘을 처리한다 |

```json
{ "type": "dialog", "open": { "state": "help_open" }, "title": "도움말",
  "close_label": { "message": "dialog_close" }, "cancel_label": "취소",
  "child": { "type": "text", "value": "내용" },
  "on_close": [{ "set_state": "help_open", "value": false }] }
```

### tour와 anchor

`tour`는 순서가 있는 `steps`를 안내하고, 각 단계는 `target` id와 같은 `anchor.id`를 찾아 강조한다. `anchor`는 자식을 감싸며 대상 id를 등록할 뿐 별도 상자나 표면을 만들지 않는다. anchor id는 동시에 마운트될 수 있는 블록끼리 유일해야 한다. 서로 다른 `when` 분기 경로에서는 같은 id를 쓸 수 있고, 한쪽의 `when` 조상 목록이 다른 쪽의 앞부분이면 함께 마운트될 수 있으므로 중복으로 거부한다.

| 블록 | 필드 | 값과 뜻 |
|---|---|---|
| `tour` | `open`, `step` | 바인딩, 안내 열림 여부와 현재 단계 key |
| `tour` | `steps` | `{ "key", "target", "title", "body" }` 배열. title과 body는 바인딩 |
| `tour` | `labels` | 선택 객체. `previous`, `next`, `done`, `skip`은 바인딩 또는 평문 문자열이며, 객체 바인딩은 16판 |
| `tour` | `on_step`, `on_close` | 단계 이동과 닫힘 동작 |
| `anchor` | `id`, `child` | 안내 표적의 고유 id와 감싸는 블록 |

```json
{ "type": "tour", "open": { "state": "tour_open" }, "step": { "state": "tour_step" },
  "steps": [{ "key": "start", "target": "start-button", "title": "시작", "body": "이 단추로 시작합니다." }],
  "labels": { "previous": { "message": "tour_previous" }, "next": { "message": "tour_next" } },
  "on_step": { "set_state": "tour_step" }, "on_close": [{ "set_state": "tour_open", "value": false }] }
```

```json
{ "type": "anchor", "id": "start-button", "child": { "type": "button", "label": "시작", "on_click": [{ "set_state": "started", "value": true }] } }
```

