---
title: CATALOG.md
description: ''
tags:
- catalog
- ui-practice
source_path: catalogs/ui-practice/CATALOG.md
id: pub_bc8e2ba65af3
category: catalog
subcategory: common
updated_at: '2026-12-12T18:31:53.586Z'
---

# 웹과 앱 UI 실전 지침 (ui-practice)

화면을 만들거나 고치는 쪽(로젤린, 시안과 HTML을 짓는 세션)과 판정하는 쪽(세라피엘, 위임자)이 같이 쓰는 실전 기준이다. 레이아웃과 여백부터 컨트롤마다 무엇을 열고 무엇을 막는지까지를 갈래로 나눴다. 갈래마다 디렉터가 실제로 짚은 사례와, 같은 이야기를 하는 공개 지침(Vercel, WAI-ARIA APG, Apple HIG, Fluent 2, GOV.UK, NN/g, Refactoring UI, MDN, web.dev, Every Layout, Radix)을 함께 적었다(261105 디렉터 지시, 카드 #1011).

## 무엇이 먼저인가

1. 프로젝트 정본: 토큰, 검수 창에 등록된 컴포넌트와 구성, 쉘 블록이 맡는 것. 공통 rules `ui-design.md` §1, §3, §10과 kaleidoscope 「앱 디자인 지침」이 정한다.
2. 디렉터 결정: 이 카탈로그에 「우리 결정」으로 적은 줄. 공개 지침과 갈리는 곳이면 우리 결정을 따른다.
3. 공개 지침: 위 둘이 말하지 않는 곳의 기본값이다. 공개 지침의 숫자를 새 CSS 값으로 옮기지 않고 프로젝트 토큰이 그 기준을 충족하는지 본다.

`ui-design.md` §0의 기본 게이트(열여덟 가지)는 그대로 착수 조건이다. 이 카탈로그는 그 게이트를 화면과 컨트롤 단위로 풀어 쓴 것이다.

## 갈래 고르기

바꾸는 것에 해당하는 갈래를 모두 읽는다. `load_skill`이 `intent`로 고른 갈래는 이 글 아래에 본문째 펼쳐져 있고, 표에서 더 걸리는 갈래가 있으면 그 `node_id`로 더 읽는다. 화면을 새로 만들면 1~5를 다 읽고, 들어간 컨트롤의 갈래를 더한다.

| 바꾸는 것 | 갈래 |
|---|---|
| 배치, 칸 나누기, 폭, 반응형, 여백, 정렬, 곡률, 테두리와 표면 | layout-spacing |
| 글자 크기와 위계, 대비, 줄바꿈, 말줄임, 숫자, 화면의 글 양과 문구 | text-copy |
| 스크롤 영역, 스크롤바, 넘침, 고정 머리와 바닥, 긴 목록 | scroll-overflow |
| 로딩, 빈 상태, 오류, 갱신과 깜빡임, 화면 튐, 알림의 자리 | states-feedback |
| 초점, 키보드, 글자 선택, 포인터와 터치, 한글 입력, 안전 영역과 가상 키보드 | interaction-platform |
| 설정과 폼의 행 배치, 입력창, 여러 줄 입력, 검색, 숫자와 날짜, 고르기, 체크와 스위치와 세그먼트, 슬라이더 | controls-input |
| 버튼과 아이콘 단추, 도구 막대, 메뉴와 우클릭 메뉴, 대화상자, 시트, 팝오버와 툴팁, 탭, 토스트 | controls-action |
| 목록 행, 표, 트리, 카드 격자, 끌어 옮기기, 이미지와 미디어, 링크 | collections-media |

## 디렉터가 가장 자주 짚은 것

260601~261105의 세션 발화와 카드 커멘트에서 디렉터의 UI 지적 570건을 모아 주제 167개로 묶었다. 아래는 가장 많이 되풀이된 열 가지와 횟수다. 화면을 넘기기 전에 이것부터 본다.

1. 여백과 간격의 크기가 틀리다(좌우 마진, 요소 사이가 너무 넓거나 좁음) 27 → layout-spacing
2. 같은 역할의 표면 재질이 다르다(유리 효과, 투명도) 19 → layout-spacing
3. 일부만 바뀌어도 화면 전체가 다시 그려져 깜빡인다 15 → states-feedback
4. 다른 칸에서 바꾼 것, 보낸 메시지가 바로 나오지 않는다 15 → states-feedback
5. 글자가 너무 작다 15 → text-copy
6. 화면에 글이 너무 많다(메타 정보, 되풀이) 15 → text-copy
7. 같은 대상이 화면마다 다른 컴포넌트다 13 → collections-media, controls-action
8. 같은 층위의 간격과 안쪽 여백이 자리마다 다르다 12 → layout-spacing
9. 글의 위계가 없다(부가 정보가 본문과 같은 무게) 12 → text-copy
10. 독립 동작이 글자 단추다(아이콘 단추여야 함) 12 → controls-action

글자 크기, 표면, 초점 외곽선 지적은 261001 기본 게이트(`ui-design.md` §0) 뒤로 세션 발화에서 줄었다. 여백 지적은 261103까지 이어졌다.

시안과 발행 페이지는 수상작(Awwwards, FWA) 수준을 목표로 하고, 그 기준에 닿을 때까지 스스로 캡처를 보며 고친다(디렉터 261022).

## 세라피엘이 가장 자주 반려한 것

261101~261212 세라피엘 화면 검수 1,643회차 가운데 반려 822회차에서 지적 2,508건을 뽑아 유형으로 묶었다(키워드 분류라 횟수는 근사, 카드 #2537). 1차 검수의 반려율이 64%다. 설계(기준본 작성)와 구현 착수 때 이 열 가지부터 본다.

1. 좁은 폭에서 가로 넘침, 잘림, 요소가 밀려나거나 0폭으로 줄어듦 181 → scroll-overflow (h-overflow, clipped-text, collapsed)
2. 표, 목록 행, 그림과 도식(좁은 폭에서 다시 그린 도식이 다른 관계를 말함 포함) 155 → collections-media
3. 여백, 간격, 정렬, 끝선 153 → layout-spacing
4. 한 줄에 놓인 단추, 메뉴, 탭의 크기와 끝선 138 → controls-action (row-mismatch)
5. 누른 뒤 초점, Tab, Esc 135 → interaction-platform (ui-design §0 14번, 15번)
6. 글 줄바꿈과 끊김(어절, 숫자, 날짜) 119 → text-copy (broken-token)
7. 로딩, 빈 상태, 오류 101 → states-feedback (ui-design §0 13번, 17번)
8. 겹침과 가림 95 → layout-spacing (overlap)
9. 글 양과 숫자 카드 줄 93 → text-copy (ui-design §0 9번, 10번)
10. 글자 크기, 대비, 위계 92 → text-copy (contrast)

반려가 두 번 넘게 이어진 화면에서 가장 흔한 모양은 지적한 자리를 고치다 이웃 폭이나 이웃 칸에 새 결함을 만든 것이다(연속 반려 88쌍 가운데 29쌍, 예 #1408, #1223, #1294). 지적을 고친 뒤에는 지적한 폭만 보지 않고 360과 넓은 폭 사이의 중간 폭, 같은 묶음의 이웃 칸을 다시 찍는다. 프로브가 통과했다고 적힌 반려가 66회차이므로 프로브 통과가 눈으로 보기를 대신하지 않는다.

## 출처 표기

갈래 본문의 대괄호는 출처다. 같은 출처는 아래 주소에서 찾는다.

| 표기 | 주소 |
|---|---|
| Vercel | https://vercel.com/design/guidelines , https://github.com/vercel-labs/web-interface-guidelines |
| APG 패턴명 | https://www.w3.org/WAI/ARIA/apg/patterns/ (dialog-modal, combobox, menu-button, tabs, slider, listbox, grid, treeview, toolbar, tooltip, switch, radio) |
| HIG 쪽명 | https://developer.apple.com/design/human-interface-guidelines/ (layout, typography, buttons, text-fields, sheets, menus, toolbars, sliders, popovers, alerts, accessibility) |
| Fluent | https://fluent2.microsoft.design/components/web/react/core/ (field, dialog, menu, toolbar) |
| GOV.UK | https://design-system.service.gov.uk/components/ (text-input, textarea, date-input, select, button, error-summary, pagination) |
| NN/g | https://www.nngroup.com/articles/ (form-design-placeholders, error-message-guidelines, skeleton-screens, infinite-scrolling-tips, indicators-validations-notifications) |
| RUI | Refactoring UI, https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886 |
| MDN 속성명 | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ (user-select, touch-action, overscroll-behavior, scrollbar-gutter, text-wrap, word-break, overflow-wrap, font-variant-numeric), KeyboardEvent.isComposing |
| web.dev | https://web.dev/articles/optimize-cls , https://web.dev/blog/viewport-units |
| EL | Every Layout, https://every-layout.dev/layouts/ (stack, sidebar, switcher) |
| Radix | https://www.radix-ui.com/primitives/docs/components/ (dialog, dropdown-menu, context-menu, popover, tooltip, slider, toast) |
| WCAG | https://www.w3.org/WAI/WCAG22/quickref/ |
| MWG 가이드 id | Chrome Modern Web Guidance, https://github.com/GoogleChrome/modern-web-guidance . 가이드 본문은 CC BY 4.0(https://creativecommons.org/licenses/by/4.0/)이고, 이 카탈로그의 MWG 줄은 그 본문을 우리말로 줄여 고쳐 옮긴 것이다. 원문은 공통 스킬 `modern-web-guidance`의 `retrieve`로 읽는다 |

우리 정본은 `ui-design §번호`, `세라피엘 기준`(세라피엘 rules `ui-ux-review-standards.md`), `kal 지침 절`(kaleidoscope 「앱 디자인 지침」), `260717 분석 번호`(소울스트림 문서 「ui/ux 검수 기준 v1」)로 적는다. 디렉터 지적은 `디렉터 YYMMDD 「원문」(화면) ×횟수`이고, 횟수는 같은 주제를 짚은 메시지 수다. 지적이 걸린 원칙은 갈래 본문의 「열 것」, 「막을 것」에 이미 들어 있다.

