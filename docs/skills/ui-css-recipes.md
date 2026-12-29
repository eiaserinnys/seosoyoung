---
title: ui-css-recipes
description: '웹 화면 CSS를 짜기 전에 읽는 구현 예시. 프로젝트별 토큰 파일, 곡률 토큰 이름, 토큰 밖 값을 세는 CSS 검사기(실행,
  기준치, 강제)와 세라피엘 검수에서 되풀이된 넘침, 간격, 글자 선택, 초점, 글자, 상태, 정렬, 색과 곡률 실수를 막는 CSS 꼴.

  '
tags:
- skill
- common-skill
- ui-css-recipes
- skill-body
source_path: skills/ui-css-recipes
id: pub_5baa8a70679a
category: skill
subcategory: common
updated_at: '2026-12-22T22:44:56.857Z'
---

# CSS로 미리 막는 것

반복되는 CSS 결함을 원인별로 막는 꼴과 프로젝트별 토큰, 곡률 토큰, CSS 검사기 사용법이다. 토큰 이름은 아래 「프로젝트별 토큰 파일」의 프로젝트 것으로 바꿔 쓰고, 같은 역할의 기존 컴포넌트가 있으면 그것을 재사용한다(`ui-design` §3). 기준의 정본은 `ui-design`이다.

## 프로젝트별 토큰 파일

| 프로젝트 | 토큰 정본 |
|---|---|
| 소울스트림 웹 v3 | `unified-dashboard/client/v3/v3-visual-system.css`의 `--v3-type-*`, `--v3-space-*`, `--v3-action-size`, `--v3-control-height`. 곡률은 `ui-design` 「곡률」 및 아래 「곡률 토큰」 |
| 소울앱 | `src/theme/tokens.ts`의 typography, 간격, 곡률(아래 「곡률 토큰」) |
| kaleidoscope | `ui/src/styles/foundation.css`의 `--ks-*` |
| 블로그(`seosoyoung-blog`) | `assets/css/00-tokens.css`의 `--type-*`, `--space-*`, 색(`--bg`, `--ink`, `--accent`, `--focus`) |
| slideshow | `web/styles/tokens.css`와 런타임 `--ui-*`, `--t-*`(정본 `shared/tokens.ts`, `web/app/tokens.ts`) |
| html 발행물 번들(`html-publish` 문서 모델 렌더) | 공통 파일 `skills/html-publish/templates/tokens.css`의 `--fs-*`, `--sp-*`, `--r-*`, 색 |
| html 발행물 단일 문서(`html-make`) | 선택한 프리셋(Index, Apple, Astryx)의 디자인 시스템과 정적 HTML 샘플(`html-design-preset` 카탈로그). 본문 기본값과 최소 크기는 `html-make` 「타이포그래피」 |

## 곡률 토큰

곡률 규칙 정본은 `ui-design` §1 「곡률」이며 아래 토큰으로 적용한다.

- 웹 정본: `packages/soul-ui/src/styles/globals.css` (`--radius-root`, `--radius-floor`, `--radius-mark`, `:root`의 `--radius-pill`, 동심 유틸리티 `rounded-in-N`; `soul-desktop/src/index.css`는 사본).
- Tailwind 클래스: `rounded-root`, `rounded-floor`, `rounded-mark`, `rounded-full`, `rounded-none`, `rounded-in-N`만 사용(`cn`이 곡률 충돌을 하나로 병합).
- 앱 정본: `soul-app/src/theme/tokens.ts` (`ROOT_RADIUS`, `FLOOR_RADIUS`, `MARK_RADIUS`, `CAPSULE_RADIUS`, `concentricRadius(inset)`, `capsuleRadius(height)`).

## CSS 검사기

소울스트림 웹, kaleidoscope, 블로그, slideshow, html 발행물 번들은 소울스트림 `scripts/check-ui-css.mjs` 사본으로 8개 규칙(토큰 파일 밖 색/글자 크기와 글꼴/곡률/간격 리터럴, 정책 파일 밖 `user-select`, `outline: none`, Tailwind 임의값 `text-[..]`와 `rounded-[..]`)을 검사한다. 기준치(`scripts/ui-css-baseline.json`) 초과 시 실패한다.

- 실행: 각 리포 루트에서 `node scripts/check-ui-css.mjs`, html 발행물 번들은 공통 파일 루트에서 `node skills/html-publish/scripts/check-ui-css.mjs`.
- `html-make` 단일 문서: `python3 $AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/check_doc_css.py <문서.html>` (기준치 0, `:focus-visible` 짝이 있는 `outline: none`만 허용, `html-make` 「CSS 기준」).
- 강제: 소울스트림, kaleidoscope, 블로그, slideshow는 CI 실행 + 다섯 곳 모두 봉인 필수 검사(`skills/seal/required_checks.yaml` `*-ui-css`) 대상. 단일 문서는 `html-publish` `publish.py`가 프리셋 표시(`data-design`, `data-astryx-theme`)나 `--css-check` 시 위반이면 1로 중단한다.
- 새 값은 토큰으로 대체한다. 수가 줄면 `--update`로 기준치를 낮추고, 불가피한 예외로 기준치를 올리거나 규칙을 끌 때는 PR 설명에 사유를 적는다. 새 리포/템플릿/프리셋도 8규칙과 기준치 0으로 시작한다.

## 넘침과 말줄임

```css
/* flex와 grid 자식은 기본 min-width: auto라 줄지 않으므로 글 칸에 0 부여 */
.row { display: flex; align-items: center; gap: var(--space-2); }
.row > .text { flex: 1 1 auto; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.row > .action { flex: none; }
.grid > * { min-width: 0; }

.prose { overflow-wrap: anywhere; }   /* 긴 URL/식별자 넘침 방지 */
.nobr { white-space: nowrap; }        /* 날짜, 시각, 숫자+단위, 코드 칩 줄바꿈 방지 */
.num { white-space: nowrap; font-variant-numeric: tabular-nums; }  /* 숫자, 날짜, 시각, 백분율, 버전 */
```

- `overflow: hidden` 상자는 그림자와 초점 링도 자르므로 안쪽 여백을 두거나 링을 안쪽으로 그린다.
- 고정 대폭(`min-width: 1800px` 등)을 쓰지 않고 좁은 폭에서 세로 전환한다.
- 한국어 글은 `body`에 `word-break: keep-all`과 `overflow-wrap: anywhere`를 함께 두고 표 칸에서 `word-break: normal`로 되돌리지 않는다.
- 파일 경로처럼 긴 한 마디는 구분자 `/` 뒤에 `<wbr>`을 두어 끝 글자까지 보이게 한다.
- 수식, SVG 도식, 표, 코드 상자는 제 안에서 가로로 스크롤하게 감싸고, 그림은 줄어들게 둔다.

```css
.scroll-wrap { max-inline-size: 100%; overflow-x: auto; }
.figure img { max-inline-size: 100%; block-size: auto; }
```

## 좁은 폭의 입력칸

```css
.field-row { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.field-row .field { flex: 1 1 var(--field-min); min-inline-size: var(--field-min); }
```

- 라벨과 입력을 한 줄에 두되, 자리가 모자라면 `flex-wrap`으로 다음 줄로 내린다.

## 간격의 소유자는 하나

```css
.stack { display: flex; flex-direction: column; gap: var(--space-3); }
.stack > * { margin: 0; }
.panel { padding: var(--space-4); }
.scroll-area { padding-block-end: var(--space-4); scroll-padding-block-end: var(--space-4); }
```

- 형제 간격은 부모 `gap` 하나로 소유하고 자식 `margin`과 중복 합산하지 않는다.
- 스크롤 영역 바닥 여백이 0이면 마지막 항목의 그림자와 초점 링이 잘린다.

## 글자 선택은 정책 파일 한 곳

```css
/* 앱 화면: 기본 끄고 읽을 내용만 열기 */
.app-shell { -webkit-user-select: none; user-select: none; }
.app-shell :is(.message-body, pre, code, .error-text, .identifier, .result-value) { -webkit-user-select: text; user-select: text; }

/* 문서형 페이지: 기본 두고 조작 요소만 막기 */
:is(button, [role="button"], [role="tab"], summary, label, .chip, th[aria-sort]) { -webkit-user-select: none; user-select: none; }
```

- `user-select`는 정책 파일에만 적는다: 소울스트림 `v3-selection-policy.css`, kaleidoscope `selection.css`, 블로그 `assets/css/05-selection.css`, slideshow `web/styles/selection.css`, html 발행물 번들 `templates/selection.css`, `html-make` `<style data-ui="selection">`.
- 여는 규칙은 막는 규칙보다 명시도가 낮으면 지므로 `:where()`로 감싸지 않는다.

## 초점 표시

```css
.control:focus { outline: none; }
.control:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; border-radius: inherit; }
.clipped .control:focus-visible { outline-offset: -2px; }
```

- `outline: none`에는 같은 규칙 묶음에 `:focus-visible` 초점 모양을 함께 두고 `border-radius: inherit`으로 요소 곡률을 따른다. 맨 `<button>` 대신 공통 버튼 컴포넌트를 쓴다. 초점 이동(`ui-design` §0의 14, 15번)은 조작으로 검증한다.

## 글자는 역할 토큰 한 줄

```css
.card-action { font: var(--v3-type-body); }
button, input, textarea, select { font: inherit; }
```

- 폼 요소는 `input`, `textarea`, `select`를 함께 지정한다. `font` 단축 속성이 앞 규칙을 덮어쓰면 역할 토큰을 다시 준다. 고정폭 글꼴은 코드, 명령어, 식별자 등 기계 문자열에만 쓰고 한글 가능 글과 드롭다운, 메뉴, 일반 라벨에는 본문 글꼴을 쓴다. 인라인 `style` 크기 지정 금지.

## 상태가 바뀌어도 자리가 튀지 않는다

```css
.header { min-block-size: var(--control-height); }
.slot[aria-busy="true"] { min-block-size: var(--row-height); }
.loading-slot { display: grid; place-items: center; min-block-size: var(--row-height); }
:is(button, [role="button"]):is(:disabled, [aria-disabled="true"]) { opacity: var(--disabled-opacity); cursor: default; }
:is([aria-current="page"], [aria-selected="true"]) { background: var(--surface-selected); }
```

- 로더와 실패 안내는 같은 자리 하나를 공유해 이중 스피너/중복 문구를 막는다.
- 호버나 선택 상태에서 `font-weight`를 바꾸어 폭이 흔들리지 않게 색, 배경, 밑줄로 구분하고 상태 변화에 필요한 자리를 미리 잡는다.

## 정렬

```css
.card { text-align: start; }
.toolbar { display: flex; align-items: center; }
.column > .item { align-self: start; }
.row-leading { flex: none; inline-size: var(--icon-slot); display: grid; place-items: center; }
```

- 한 줄 컨트롤은 같은 `size` 변형을 사용한다.

## 색과 곡률

```css
.chip { color: var(--text-secondary); background: var(--surface-2); border-radius: var(--radius-small); }
.inner { border-radius: calc(var(--radius-window) - var(--space-2)); }
```

- 색을 hex/`rgb()`로 직접 쓰지 않는다(JS는 CSS 토큰 조회). 보조 글은 투명도 대신 보조 글 토큰을 쓴다. 고정 토스트/배너는 지정 자리와 쌓임 순서를 지키고 단추 위 새 고정 요소를 올리지 않는다.

## 머리 바 고정

```css
.site-header { position: sticky; top: 0; z-index: 10; background: var(--bg); border-bottom: var(--border-width) solid var(--line); }
.site-header > .wrap { min-block-size: var(--header-height); display: flex; align-items: center; }
.header.wrap { box-shadow: 0 0 0 100vmax var(--bg); clip-path: inset(0 -100vmax); }
html { scroll-padding-top: calc(var(--header-height) + var(--space-4)); }
```

- 표 고정 열(`position: sticky; left: 0`)과 떠 있는 단추는 머리 바보다 낮은 `z-index`를 쓴다.
- 머리 바 조상에 `overflow: hidden`/`auto`를 두지 않는다(sticky 해제 방지).
- 바탕은 불투명 색 또는 정해진 유리 표면 토큰을 써서 밑 글자 비침을 막는다.

