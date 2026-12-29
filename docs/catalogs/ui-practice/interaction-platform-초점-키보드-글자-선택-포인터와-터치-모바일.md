---
title: 'interaction-platform: 초점, 키보드, 글자 선택, 포인터와 터치, 모바일'
description: ''
tags:
- catalog-shard
- ui-practice
- interaction-platform
source_path: 'catalogs/ui-practice/CATALOG.md/interaction-platform: 초점, 키보드, 글자 선택,
  포인터와 터치, 모바일'
id: pub_ad8b52ea7a28
category: catalog
subcategory: common
updated_at: '2026-12-12T18:31:53.076Z'
---

# interaction-platform: 초점, 키보드, 글자 선택, 포인터와 터치, 모바일

## 초점과 키보드

열 것
- 모든 흐름이 키보드로 된다. 합성 컨트롤은 APG 패턴의 초점 이동과 키를 따른다 [Vercel, APG].
- 초점 표시는 `:focus-visible`로 키보드에서만 보이고, 모양은 프로젝트 포커스 스타일(채팅 입력창이 쓰는 것)이다. 묶인 입력의 바깥 테두리는 `:focus-within`이다 [MDN :focus-visible, ui-design §0 6번].
- 초점 고리는 강조 바탕 위에서도 보이는 대비를 갖는다. 고리를 바꾸면 강조 단추, 링크, 토글, 슬라이더를 같은 장면에서 본다.
- 겹 표면(대화상자, 메뉴, 시트)은 열 때 안으로 초점을 옮기고, 닫으면 연 요소(지웠으면 이웃)로 돌려준다 [APG dialog-modal, kal 지침 12절].
- 데스크톱에서 화면의 주 입력이 하나면 자동 초점을 줄 수 있다 [Vercel 「Autofocus for speed」].
- 검색 결과나 링크로 다른 화면의 대상에 가면, 그 대상이 있는 자리로 가서 선택된 상태로 보인다.
- 편집 중에 스크롤바를 누르거나 스페이스를 쳐도 편집이 깨지지 않고, 편집을 마치면 커서가 칸에서 빠진다.
- 창 크기를 바꿔도 초점, 입력 중인 글, 열린 팝오버의 자리가 그대로다 [세라피엘 반려 #2061] [ui-design §0 18].

막을 것
- 브라우저 기본 사각 포커스 외곽선. 둥근 디자인에서 각진 외곽선이 보이면 결함이다 [ui-design §0 6번, 260717 분석 4].
- 대체 표시 없이 `outline: none`으로 초점을 지우는 것 [Vercel, MDN :focus-visible].
- 양수 `tabindex`로 순서를 억지로 정하는 것 [APG dialog-modal].
- 휴대폰에서 진입하자마자 자동 초점을 주어 키보드가 화면을 밀어 올리는 것 [Vercel].
- 키보드 단축키를 QWERTY에만 맞추는 것. 플랫폼 기호(⌘, Ctrl)를 바꿔 보인다 [Vercel].

디렉터 지적
- 디렉터 260716 「모든 요소가 둥근 사각형인데 이렇게 사각형인 외곽선 요소가 보이면 안 되지.」(소울스트림 웹 v3 플래너) ×6
- 디렉터 260703 「해당 세션이 선택 및 포커스 된 상태가 되어야 해.」(소울스트림 웹 대시보드 검색)
- 디렉터 260724 「편집 모드에서 스크롤바를 클릭하면 편집 모드가 풀려버리네.」(업무 보드 뷰)
- 디렉터 260724 「제목 편집창에서 스페이스가 동작하지 않음」(업무 보드 뷰)

## 글자 선택

열 것
- 앱 화면은 기본으로 끄고 내용만 연다. 단추, 탭, 메뉴, 칩, 토글, 도구 막대, 컨트롤 바, 캔버스 위 오버레이, 눌러서 정렬하는 표 머리, 고르는 목록 행의 글과 앱 화면의 배지, 입력 이름표, 구역 이름표는 `user-select: none`이다 [ui-design §0 11번, 세라피엘 기준] [screen-probe control-selectable].
- 본문, 코드, 오류 문구, 식별자, 결과 값처럼 읽고 복사할 글은 `user-select: text`다. 통째로 복사할 짧은 값은 `user-select: all`도 된다 [MDN user-select].
- 문서형 페이지는 기본을 두고 조작 요소만 막는다 [ui-design §0 11번].
- 눌리는 행의 글이 문서 내용이면, 누름과 두 번 누름으로는 선택되지 않고 끌면 선택되며, 끌기를 마쳐도 행 동작이 돌지 않는다 [ui-design §0 11번].
- 끄는 동안(슬라이더, 크기 조절, 끌어 옮기기)은 그 영역의 선택을 막고 끌리는 요소에 `inert`를 준다. 끝나면 되돌린다 [Vercel 「Clean drag interactions」].
- 프로젝트 정본이 있으면 그것을 쓴다(kaleidoscope `ui/src/styles/selection.css`).

막을 것
- 페이지 전체 `user-select: none`으로 복사까지 막는 것 [MDN user-select, 세라피엘 기준].
- 본문에서 시작한 끌기가 조작 요소까지 번져 선택 강조가 퍼지는 것 [세라피엘 기준].
- 조작 요소를 두 번 누르거나 연타했을 때 글이 파랗게 선택되는 것 [ui-design §0 11번].


## 포인터와 터치

열 것
- 보이는 것과 누르는 자리가 같다. 보이는 크기가 24px보다 작으면 누르는 자리를 24px 이상으로 넓히고, 휴대폰은 44px 이상이다 [Vercel]. Apple은 44×44pt를 권한다 [HIG buttons] [screen-probe small-target].
- 체크박스와 라디오는 이름표와 상자가 한 누름 자리다. 눌릴 것처럼 보이는 곳은 다 눌린다(죽은 자리 없음) [Vercel 「No dead zones」].
- 터치 컨트롤은 `touch-action: manipulation`으로 두 번 탭 확대를 막는다. 탭 강조색(`-webkit-tap-highlight-color`)은 일부러 정한다 [Vercel, MDN touch-action].
- 단추와 링크에는 올림 상태가 있고, 누르는 동안의 상태가 보인다 [Vercel, HIG buttons].
- 끌기, 밀기, 집기는 누름과 키보드로 같은 일을 하는 대안이 있다 [Vercel 「Gestures have alternatives」].
- 끌기 면은 브라우저가 맡을 축을 `touch-action`으로 미리 정하고, `pointercancel`도 끝내기와 정리 경로에서 받는다 [MDN touch-action].
- 이동은 `<a href>`라서 ⌘/Ctrl+누름, 가운데 누름, 새 탭이 된다 [Vercel 「Links are links」].
- 가로로 이어진 칸(레인)은 끌거나 밀어 옆으로 넘기고, 놓으면 칸 경계에 맞춰 멈춘다(`scroll-snap-type`).

막을 것
- 페이지 전체 `touch-action: none`으로 확대를 막는 것 [MDN touch-action].
- 눌러서 동작하는 `div`, `span`. 실행은 `<button>`이다 [Vercel].
- 끌기와 밀기에서 잡은 대상 말고 주변 칸이 함께 들썩이는 것.
- 우클릭에 브라우저 메뉴(뒤로, 새로 고침, 검사)가 뜨는 앱 화면. 메뉴가 없는 자리의 우클릭은 아무 일도 하지 않는다 [kal 지침 12절].

디렉터 지적
- 디렉터 261002 「메인 화면에서 좌우 드래그로 옆 레인을 볼 수가 없네.」(카드 기반 대시보드 메인 화면) ×2
- 디렉터 261017 「카드에서 스와이프할 때 카드만 스와이프 되도록 처리.」(소울앱 iOS 카드 뷰) ×2

## 한글 입력(IME)

열 것
- Enter로 보내거나 고르는 처리 앞에서 `event.isComposing`(또는 `keyCode === 229`)을 보고 조합 중이면 건너뛴다. 조합 상태는 `compositionstart`, `compositionend`로 따라간다 [MDN isComposing, compositionend].
- 자동완성과 추천 목록도 조합 중의 화살표와 Enter를 가로채지 않는다.
- 입력값은 앞뒤 공백을 다듬어 저장한다. 입력기가 덧붙인 공백으로 오류가 나지 않게 한다 [Vercel 「Text replacements」].

막을 것
- 한글 마지막 글자를 확정하는 Enter가 전송까지 해서 같은 글이 두 번 가거나 마지막 글자가 남는 것 [MDN isComposing].
- 숫자만 받는 칸이라고 글자 입력 자체를 막는 것. 받고 나서 안내한다 [Vercel 「Don't block typing」].


## 모바일과 네이티브

열 것
- 화면 끝까지 칠하는 배치는 `env(safe-area-inset-*)`를 여백에 넣는다. 바탕은 끝까지, 제목과 돌아가기, 닫기, 입력, 저장 단추의 글과 누름 자리는 시스템 영역 밖이다 [MDN env, 세라피엘 기준 「네이티브 안전 영역과 돌아가기」].
- 안전 영역 여백은 화면 틀, 내비게이터, 내부 패널 가운데 하나만 맡는다. 고정 숫자로 상태 표시줄을 피하지 않는다 [세라피엘 기준].
- 전체 높이는 목적에 맞춰 `svh`(안정)나 `dvh`(현재)를 쓴다. `100vh`만 쓰면 바닥 단추가 브라우저 막대 뒤로 간다 [web.dev viewport-units].
- 웹 입력의 글자는 휴대폰에서 16px 이상이다. iOS Safari가 초점 때 확대하지 않는다 [Vercel].
- 키보드 모양은 `inputmode`(numeric, decimal, email, tel, url, search), 실행키는 `enterkeyhint`(search, send, next, done)로 맞춘다 [MDN inputmode, enterkeyhint].
- 가상 키보드가 열려도 입력창과 보내기 단추가 보인다. 목록에서 상세를 열었으면 돌아가기를 실제로 눌러 이전 목록으로 돌아오고, 모달은 닫아 원래 화면으로 온다 [세라피엘 기준].
- 밀어서 닫는 화면에도 같은 결과의 단추를 둔다 [HIG accessibility]. 하위 화면에는 늘 돌아가기 단추가 있다.
- 앱 머리의 돌아가기와 단추는 상태 표시줄 아이콘과 같은 정렬선에 맞춘다.
- 접는 기기를 펼친 화면처럼 두 칸이 되면, 단추는 그 칸의 끝선에 붙고 남는 자리를 빈 채로 두지 않는다.
- 어두운 테마는 `<html>`에 `color-scheme: dark`, `<meta name="theme-color">`는 페이지 바탕색이다. Windows 어두운 모드의 기본 `<select>`는 바탕색과 글자색을 직접 준다 [Vercel, MDN color-scheme].
- `prefers-reduced-motion`이면 움직임을 줄이되 정보는 다른 방식으로 남긴다 [MDN prefers-reduced-motion].

막을 것
- `user-scalable=no`, `maximum-scale=1`로 확대를 막는 것 [Vercel].
- `100dvh`가 가상 키보드 높이까지 빼 준다고 믿는 것 [web.dev viewport-units].
- 안전 영역이 모두 0인 기본 하니스 화면만 보고 통과시키는 것. 0이 아닌 위아래 안전 영역을 실제 화면 틀에 주고 본다 [세라피엘 기준].

디렉터 지적
- 디렉터 260731 「소울앱 채팅 창에서 좌상단 백버튼이 없네.」(소울 앱 채팅) ×4
- 디렉터 260731 「네 줄 입력하면 네번째 줄부터는 키보드에 반쯤 가리고 그 아래는 안 보여.」(소울 앱 새 세션 창) ×4
- 디렉터 260728 「모바일 뷰 한 번 체크. 지도가 다 가려」(경제 순환 지도 사이트) ×3

