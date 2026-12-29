---
title: CATALOG.md
description: ''
tags:
- catalog-body
- web-ui-motion
source_path: catalogs/web-ui-motion/CATALOG.md
id: pub_17563149c59b
category: catalog
subcategory: common
updated_at: '2026-12-05T17:26:17.931Z'
---

# web-ui-motion (웹 UI 모션과 인터랙션 309선)

[Subframe Motion](https://www.subframe.com/motion)의 React 모션 예제 309개를 화면 용도로 묶은 카탈로그다. 예제 표는 이 카드의 하위 카드 네 장(샤드)에 있고, 표에는 이름과 갈래, 쓰는 곳, 원본으로 가는 예제 slug만 둔다. 코드는 쓸 때마다 Motion MCP로 받는다.

## 쓰는 곳과 쓰지 않는 곳

- 쓴다: `html-make`로 만드는 발행 페이지, 랜딩, 서재 실험실 같은 인터랙티브 페이지와 교구, 빌드하는 React 프로젝트. 특히 정보를 글 대신 움직임과 조작으로 보여 줄 때 먼저 찾는다(261024 디렉터 지시). 비교는 전후 슬라이더, 상태 변화는 토글과 모핑, 순서는 단계 전환과 스크롤 연출, 구조는 도식 연결선과 분해도, 수치 변화는 카운터와 차트 움직임으로 전한다.
- 쓰지 않는다: 소울스트림 웹과 앱. 컴포넌트 검수 창에 없는 구성은 쓰지 않는다(`ui-design.md` §10). 영상 연출의 카메라 움직임과 장면 전환은 `camera-motion` 카탈로그다.
- 프리셋이 먼저다. 예제의 색, 글꼴, 모서리, 그림자는 선택한 디자인 프리셋 토큰으로 바꾼다. Index 프리셋에는 그림자와 둥근 모서리가 없고, 상호작용이 없는 정적 보고서에 장식용 움직임을 더하지 않는다(`html-make`).

## 네 샤드

| 샤드 | Subframe 갈래 | 수 | 묶음 |
|---|---|---|---|
| 컨트롤과 피드백 | Components & interactions | 79 | 버튼과 눌림 피드백, 토글과 슬라이더와 다이얼, 입력과 폼, 메뉴와 탭과 패널, 알림과 진행 |
| 콘텐츠, 데이터, 미디어 도구 | Components & interactions | 68 | 카드와 이미지, 차트와 숫자, 목록과 표, 채팅과 에이전트, 편집 도구, 오디오와 음성 |
| 애니메이션 | Animation & motion | 96 | 글자 효과, 스크롤 연출, 이미지와 갤러리, 펼침과 장면 전환, 도식과 설명, 배경과 장식, 물리 조작, 움직임 설계 |
| WebGL 셰이더 | WebGL & shaders | 66 | 배경과 분위기, 재질, 인쇄 질감과 패턴, 이미지 효과와 전환, 과학과 광학 |

## 자주 찾는 예제

| 하려는 것 | 예제 slug와 이름 |
|---|---|
| 주요 버튼의 반응 | `magnetic-button` Magnetic hover button, `shimmer-button` Shimmer border button, `hold-to-confirm` Hold-to-confirm button |
| 카드와 비교 | `card-flip` 3D card flip, `tilt-card` 3D tilt card, `image-comparison` Before and after image slider |
| 탭, 펼침, 시트 | `sliding-tabs` Sliding segmented control, `spring-accordion` Animated accordion, `command-launcher` Command palette, `snap-sheet` Bottom sheet with snap points |
| 숫자와 차트 | `animated-number` Animated number counter, `allocation-ring` Animated donut chart, `sort-choreography` Bar chart race |
| 글자 효과 | `text-scramble` Text scramble effect, `word-reveal` Split text reveal, `marquee` Infinite text marquee, `tempo-type` Kinetic typography |
| 스크롤 연출 | `poem-scroll` Scroll text reveal, `folio-stack` Sticky scroll card stack, `parallax-plates` Parallax image carousel |
| 히어로 배경과 재질 | `liquid-chrome` Liquid metal chrome shader, `aurora-curtain` Aurora background shader, `halftone-sculpture` Halftone dot shader, `frosted-orbit` Frosted glass shader |

## 고르는 순서

1. 보여 줄 것(비교, 상태 변화, 순서, 구조, 수치)을 먼저 정한다. 움직임은 어디서 왔는지 설명하거나, 입력을 확인하거나, 바뀐 것을 보여 주거나, 다음 행동을 알릴 때만 넣는다. 자주 쓰는 동작에는 움직임을 거의 주지 않는다.
2. 샤드 표에서 후보를 두세 개 고른다. 표에 맞는 것이 없으면 MCP의 `search_motion_examples`에 원하는 효과를 말로 적어 찾는다.
3. `get_motion_example`로 코드와 adapt 노트를 받고, 미리보기 이미지나 원본 페이지로 실제 모습을 확인한다.
4. adapt 노트가 짚는 움직임 코드는 그대로 두고 내용(글, 데이터, 이미지, 색)만 바꾼다. 색, 모서리, 그림자, 글꼴은 프리셋 토큰으로 옮긴다.
5. reduced-motion 처리와 키보드 동작을 지우지 않고, 호버와 누름, 포커스, 키보드, 줄인 움직임, 좁은 화면을 실제로 확인한다.

## 코드 받는 법

- Motion MCP 주소는 `https://mcp.subframe.com/motion/mcp`이고 계정이 필요 없다. 도구는 `search_motion_examples`(query, category, runtime, limit 최대 30), `get_motion_example`(slug), `get_motion_guidance`(topics) 셋이다.
- 우리 에이전트 프로필에는 이 MCP가 등록돼 있지 않다. 초기화 없이 HTTP로 바로 부를 수 있으므로 curl로 받는다.

```bash
curl -sS https://mcp.subframe.com/motion/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_motion_example","arguments":{"slug":"magnetic-button"}}}' \
  | sed -n 's/^data: //p' > magnetic-button.json
jq -r '.result.structuredContent.code' magnetic-button.json > MagneticButton.tsx
jq -r '.result.structuredContent | .adapt, .packages, .reducedMotion, .limitations' magnetic-button.json
```

- 검색은 같은 형식에 `"name":"search_motion_examples","arguments":{"query":"glowing border around a pricing card","limit":8}`를 넣고 `.result.structuredContent.examples[]`의 `slug`와 `commonName`을 읽는다. 지침은 `get_motion_guidance`에 `"topics":["timing","accessibility"]`처럼 준다(principles, timing, enter-exit, feedback, scroll, ambient, text-and-numbers, performance, accessibility, adapting).
- `get_motion_example` 응답의 필드: `code`(전체 TSX), `adapt`(움직임을 만드는 코드와 바꿀 곳), `packages`(없으면 React만), `assets`(이미지 경로, 내려받을 주소, 라이선스), `reducedMotion`, `limitations`, `license`, `adaptedFrom`(원작), `related`(비슷한 예제).

## 정적 HTML로 옮길 때

- 예제는 React 컴포넌트다. React만 쓰는 예제가 221개, `motion` 패키지(motion@12)를 쓰는 예제가 22개, WebGL로 그리는 예제가 66개다.
- 빌드 없는 단일 HTML에는 React를 끌어오지 않고 옮긴다. adapt 노트가 짚는 상태와 수치(거리, 시간, 스프링 값)를 가져와 Pointer Events, CSS transition, Web Animations API, requestAnimationFrame으로 다시 쓴다. 간단한 트윈 하나 때문에 라이브러리를 더하지 않는다.
- WebGL 예제의 셰이더 문자열은 그대로 쓸 수 있다. 캔버스 생성, uniform 갱신 루프, 크기 맞춤만 바닐라로 다시 쓰고, CSS 대체 화면과 context-loss 처리, 줄인 움직임에서 멈춘 한 장면을 남긴다.
- `motion` 패키지 예제의 스프링은 motion의 바닐라 `animate`나 직접 쓴 스프링으로 옮긴다. 끌기와 시트처럼 손짓이 있는 조작은 도중에 끊고 이어 갈 수 있게 둔다.
- 이미지 자산은 예제가 `/motion/assets/` 경로로 부른다. 쓰려면 `assets`의 주소에서 받아 발행 자산 저장소에 올리고 경로를 바꾼다.

## 움직임 기준

Subframe 지침의 기준값이다. 프로젝트에 정해진 움직임 기준이 있으면 그쪽이 먼저다.

| 대상 | 길이 |
|---|---|
| 호버, 누름, 토글 | 100~200ms |
| 툴팁, 메뉴, 팝오버 | 150~250ms |
| 대화상자, 서랍, 토스트 | 200~350ms |
| 페이지 전환 | 300~500ms |

- 사라질 때는 나타날 때보다 3분의 1쯤 빠르게 한다. 메뉴와 툴팁은 4~12px만 움직이고 0.95~0.98 크기에서 시작한다.
- `prefers-reduced-motion`을 지키고 실행 중 설정 변경에도 반응한다. 큰 이동은 페이드나 즉시 바뀜으로 바꾸고, 꼭 필요한 피드백은 남기며, 계속 도는 배경은 멈춘 한 장면으로 그린다.

### 끊기지 않게

예제를 옮기거나 새로 짤 때 지킨다. 예제 코드가 어기면 옮기면서 고친다.

- 움직임은 `transform`과 `opacity`로 만든다. 폭, 높이, 위치, 여백 같은 배치 속성과 색, 그림자, 마스크, 그라디언트 같은 칠 속성은 작은 요소의 한 번짜리 효과에서만 움직인다.
- 한 프레임 안에서 배치 값 읽기와 쓰기를 번갈아 하지 않는다. 배치가 바뀌는 효과는 처음과 끝을 한 번씩 재고 그 차이를 `transform`으로 움직인다(FLIP).
- 스크롤에 맞춘 움직임을 `scroll` 이벤트나 `scrollY` 읽기로 몰지 않는다. CSS 스크롤 타임라인(`animation-timeline: view()`, `scroll()`)을 쓰고, 지원하지 않는 브라우저에는 `IntersectionObserver`로 상태만 바꾸는 폴백을 둔다.
- 계속 도는 움직임(셰이더 배경, 반복 루프, `requestAnimationFrame`)은 화면 밖으로 나가거나 탭이 숨으면 멈춘다(`IntersectionObserver`, `visibilitychange`). 멈출 조건이 없는 `requestAnimationFrame` 루프를 두지 않는다.
- `will-change`는 움직이는 동안에만 붙였다 뗀다. 큰 면의 `blur()`와 `backdrop-filter`는 움직이지 않고, 흐림을 움직일 때는 작은 요소의 한 번짜리 효과로 8px까지만 쓴다.
- 움직이는 CSS 변수는 그 요소에만 두고, 상속되는 자리(`:root`, 큰 컨테이너)에서 바꾸지 않는다.

## 라이선스

- 309개 모두 MIT다(261029 MCP 전수 조회, 예제 페이지의 MIT 표기와 소스 머리의 허가 문구로 확인). 코드를 쓰면 소스 머리의 저작권 줄과 허가 문구를 남긴다.
- 다른 라이브러리를 옮긴 예제 42개(Magic UI, Motion Primitives, Kokonut UI, Interior)도 원작이 MIT다. 소스 머리의 원작 링크와 원작자 저작권 줄을 지우지 않는다. 샤드 표의 비고 `원작`이 이 예제다.
- 이미지 자산은 CC0 1.0과 Unsplash 라이선스다.
- 카탈로그에는 코드를 옮기지 않는다. 쓸 때마다 받아 최신 판을 쓴다.
- 「끊기지 않게」 절은 [ibelick/skills](https://github.com/ibelick/skills)의 `fixing-motion-performance`(MIT)를 줄여 고쳐 옮겼다.

