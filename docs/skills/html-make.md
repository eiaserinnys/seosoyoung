---
title: html-make
description: 'Index(미지정이면 항상), Apple 또는 Astryx(사용자가 말했을 때만) 프리셋으로 보고서, 대시보드, 랜딩 페이지
  등 시각적으로 정리된 HTML을 제작한다. "HTML 만들어", "예쁜 페이지로 정리해" 요청 시 사용하고, URL 공유가 필요하면 html-publish로
  발행한다.

  '
tags:
- skill
- common-skill
- html-make
- index
- apple
- astryx
- skill-body
- design-preset
source_path: skills/html-make
id: pub_73c328621577
category: skill
subcategory: common
updated_at: '2026-12-28T16:31:47.746Z'
---

# html-make

단일 HTML 문서를 Index, Apple 또는 Astryx 디자인 프리셋으로 제작한다. 사용자가 다른 스타일을 말하지 않은 새 문서는 종류와 관계없이 모두 Index로 만든다. 한 문서에서 서로 다른 디자인 시스템을 혼합하지 않는다.

## 스타일 결정 정본

스타일은 `html-make`에서 한 번만 결정한다. `html-publish`는 선택된 스타일을 보존하며 재판정하거나 교정하지 않는다.

1. 사용자가 Index(또는 인덱스, 장부형)를 명시하면 Index
2. 사용자가 Apple을 명시하면 Apple
3. 사용자가 Astryx를 명시하면 Astryx
4. 사용자가 참고 자료(사이트, 그림, 영상)를 주며 그 느낌으로 만들라고 하면 프리셋 대신 그 자료에서 뽑은 취향(Taste)
5. 새 문서이고 사용자가 위 1~4를 말하지 않았으면 문서 종류와 관계없이 Index다. 에세이, 서사, 긴 해설, 대시보드, 이미지 모음도 Index로 짜며(짜는 법은 「Index 디자인 시스템」의 「쓰는 문서」), 문서 성격이나 다른 스킬의 권장을 근거로 Apple이나 Astryx로 바꾸지 않는다
6. 기존 문서를 수정하거나 보강하며 재디자인 요청이 없으면 기존 스타일 보존

사용자가 둘 이상의 프리셋을 함께 말했으면 혼합하지 말고 하나를 확인한다. 공통 품질 규칙만 공유하며 색상, 재질, radius, shadow, 컴포넌트 형태, 동작 성격은 선택한 디자인 시스템 하나만 따른다.

Taste는 참고 자료를 실측한 캔버스의 값과 조각으로 짓고 프리셋 카드는 읽지 않는다. 캔버스가 없으면 먼저 만든다.

```link
call: extract-taste
when: 사용자가 참고 자료를 주며 그 느낌으로 만들라고 할 때
```

## 스타일 식별자

새 HTML 루트에 선택한 스타일을 기록한다.

```html
<!-- Index -->
<html lang="ko" data-design="index">
<!-- Apple -->
<html lang="ko" data-design="apple">
<!-- Astryx -->
<html lang="ko" data-design="astryx" data-theme="light" data-astryx-theme="neutral">
<!-- Taste -->
<html lang="ko" data-design="taste">
```

기존 문서에 `data-astryx-theme`만 있으면 Astryx로 식별한다.

## 필수 선행: 선택한 프리셋만 읽기

HTML을 만들기 전에 아래 `html-design-preset` 표에서 선택한 프리셋의 두 카드(디자인 시스템 + 정적 HTML 샘플)만 읽는다. 스타일 비교 요청이 없으면 선택하지 않은 프리셋 상세를 읽거나 혼입하지 않는다.

```link
include: html-design-preset
```

## Index 프리셋

정본: 「Index 디자인 시스템」과 「Index 정적 HTML 샘플」.

- 목차가 곧 요약인 장부형 문서다. 섹션마다 결론 한 문장(주장)과 대표 수치 하나를 장부 줄로 세우고, 브라우저 기본 스크롤(휠, 트랙패드, 터치 드래그)로 내려가면 화면 70% 선을 지나는 줄이 차례로 펼쳐진다.
- 「보고서와 문서의 짜임」은 머리의 리드가 문제와 맥락을, 처음 펼쳐진 첫 섹션이 핵심 결론과 전체 구상 그림을 맡고, 이후 섹션이 논문식 본문 장이 되는 식으로 옮긴다(세부는 「Index 디자인 시스템」의 「글쓰기 규칙」).
- 처음 열 때는 첫 섹션과 펼침선 위에 놓인 줄만 열려 있고, 한 번 펼쳐진 줄은 다시 접히지 않는다. 펼침 아이콘이나 「모두 펼치기」 단추를 두지 않는다.
- 장식은 괘선과 여백뿐이며 그림자와 둥근 모서리(`border-radius`)를 쓰지 않는다.
- 한글과 본문은 Pretendard Variable, 줄 번호와 그림 눈금 숫자만 IBM Plex Mono를 쓴다.
- 장부 줄 자체가 목차이므로 사이드 목차를 두지 않는다(아래 「문서 목차의 배치와 스크롤」 미적용, 정본은 「Index 디자인 시스템」).
- 수치 장부(`.summary-stats`)는 어느 섹션이든 본문 맨 앞에 두지 않는다(아래 「제목 아래 숫자 카드 줄 금지」). 장부 줄의 대표 수치는 주장 문장과 한 줄로 묶인 목차라 대상이 아니다.

## Apple 프리셋

정본: 「Apple 디자인 시스템」과 「Apple 정적 HTML 샘플」. 출발점은 apple-design 리포(`https://github.com/emilkowalski/skills/tree/main/skills/apple-design`, `SKILL.md`)다.

일반적인 "깔끔한 웹 디자인"으로 희석하지 않고 아래 성격을 보존한다.

- pointer-down부터 시작하는 즉각적 반응, 직접 조작과 1:1 추적
- 현재 presentation value에서 다시 시작하는 interruptible motion, 사용자 속도 인계와 momentum projection
- spring 기반 연속 동작, 대칭 공간 이동, rubber-banding과 부드러운 경계
- 기능적 계층을 드러내는 반투명 material과 depth
- 크기별 optical sizing, tracking, leading, 절제와 명확한 위계
- light, dark와 접근성 설정 적응

명백한 코드 오류, 브라우저 미지원, 성능과 접근성 fallback만 보강한다. Apple 동작을 고정 CSS ease, 과도한 카드 UI, 일반 SaaS 대시보드 스타일로 바꾸지 않는다. 정적 보고서에 장식용 spring이나 bounce를 억지로 넣지 않고, drag, sheet, carousel처럼 gesture가 있는 경우에만 spring, velocity handoff, interruptibility를 구현한다.

## Astryx 프리셋

정본: 「Astryx 디자인 시스템」과 「Astryx 정적 HTML 샘플」.

- raw color, spacing, radius, shadow 값은 root token layer에만 두고, 컴포넌트 CSS는 Astryx 의미 토큰을 사용한다.
- `data-theme`와 `data-astryx-theme`를 보존한다.
- surface, table, badge, button, navigation, diagram은 Astryx 리소스 구조를 따른다.
- React 앱이나 빌드 가능한 프론트엔드에서는 실제 Astryx 패키지와 CLI를 사용한다.
- 보고서와 대시보드는 dense하고 scan 가능하게 만든다.

## 보고서와 문서의 짜임

조사, 분석, 설계, 토의 결과, 방안 정리처럼 읽을 문서는 프리셋과 관계없이 도입과 본문 두 단으로 짠다. 도입은 처음 읽는 독자가 무슨 문제이고 답이 무엇인지 아는 두괄식 요약이고, 본문은 그 답에 이른 길을 처음부터 따라가는 논문식 전개다. 인사이트 아티클과 다이제스트는 각 스킬의 에디토리얼 정본을 따른다.

### 도입: 맥락 위에 세운 결론

1. **문제와 맥락**: 무엇을 다루는 문서이고 왜 이 질문을 묻는지, 처음 읽는 독자가 알아야 할 배경과 전제를 먼저 세운다. 대화나 작업 중에 만든 이름과 약어는 여기서 처음 풀어 쓴다.
2. **핵심 결론**: 그 맥락을 바탕으로 답을 문장으로 쓴다. 숫자는 무엇의 값인지와 함께 결론 문장 안에 쓰고, 숫자만 세우거나 앞에서 풀지 않은 용어로 결론을 말하지 않는다.
3. **전체 구상 그림**: 구성 요소, 단계, 안이 여럿 얽힌 주제면 결론 바로 뒤에 전체 구상을 한눈에 보이는 개념 다이어그램 한 장을 둔다. 본문 장들은 이 그림의 부분 이름을 그대로 쓴다. 구조가 단순하면 생략한다.

도입의 문장은 「시각적 직관성과 불필요한 텍스트 배제」의 줄임 대상이 아니다. 낱말, 라벨, 수치로 줄이지 않고 문장으로 쓰며, 그림이 이 문장을 대신하지 않는다.

### 본문: 논문식 전개

도입의 결론을 처음부터 다시 따라갈 수 있게 아래 순서로 장을 세운다. 문서에 없는 장은 빼거나 합치되 순서는 바꾸지 않는다.

1. 문제 정의와 제약: 풀 문제, 목표, 주어진 조건과 범위, 판단 기준
2. 접근 방식과 전체 설계: 어떻게 풀었고 각 부분이 어떻게 맞물리는가
3. 비교 분석과 검증 근거: 다른 안보다 왜 나은가, 무엇으로 확인했는가(실측과 추정을 구분)
4. 한계와 남은 쟁점: 확인하지 못한 것, 갈리는 판단, 위험
5. 결론과 실행 순서: 정한 것과 다음에 할 일

### 판마다 독립 문서로 쓴다

지적을 받아 다시 내는 판도 앞 판, 대화, 커멘트를 읽지 않은 독자를 기준으로 처음부터 완결되게 쓴다. 「지적하신 세 가지는」, 「앞 판에서 바꾼 것은」처럼 직전 대화를 전제로 한 도입과 후속편 서술을 쓰지 않고, 지적으로 바뀐 내용은 해당 장 본문에 녹인다. 지적에 대한 답은 카드 결과 보고나 대화 답변에 쓰고, 판 사이 변경 내역이 꼭 필요하면 문서 맨 아래 접힘 하나에 둔다.

### 도입만 읽고 이해되는가

저장과 발행 전에 앞 대화를 모르는 독자의 눈으로 제목과 도입만 읽고 세 물음에 답한다. 하나라도 막히면 발행하지 않고 도입과 본문의 짜임을 다시 세운다.

1. 무슨 문제를 다루는 문서인가
2. 무엇을 어떻게 풀려는가
3. 그래서 결론이 무엇인가

## 공통 품질 규칙

공통 규칙은 시각 스타일을 결정하지 않으며, 실제 표현은 선택한 프리셋으로 구현한다. 웹 화면 공통 실전 기준은 아래 카탈로그에서 해당 갈래를 읽고, 아래 절이 카탈로그와 겹치면 아래 절이 먼저다.

```link
pick: catalog
axis: [ui.practice]
note: 페이지에 든 배치와 컨트롤의 갈래를 읽는다
```

대화상자, 팝오버, 폼, 스크롤 그림자, 화면 전환, 이미지 우선순위 같은 브라우저 기능은 아래 스킬의 구현 가이드와 폴백을 따른다(프리셋과 아래 절이 우선).

```link
call: modern-web-guidance
when: 페이지에 대화상자, 폼, 스크롤, 움직임 같은 브라우저 기능을 짤 때
```

### 시각적 직관성과 불필요한 텍스트 배제

HTML 작업은 시각 요소와 UI 구성 자체로 정보를 전달하고 불필요한 설명 텍스트는 배제한다.

- 구조, 흐름, 비교, 수치 대비, 상태 변화는 줄글 대신 다이어그램, 인출선 분해 뷰, 부위 하이라이트, 상태 전환 인터랙션, 배치 위계로 전달한다.
- 시각 요소나 UI 배치만으로 알 수 있는 사실을 본문, 부제, 캡션, 안내 문구로 되풀이하지 않는다.
- 모든 글은 `ui-design.md` §0의 9번(꼭 필요한가, 줄일 수 있는가, 눈에 덜 띄게 할 수 있는가)을 통과한 것만 남긴다. 문장은 구나 낱말, 수치와 짧은 라벨로 줄이고 부연은 접힘이나 보조 위계로 내린다.
- 보고서 도입의 문제와 맥락, 결론 문장은 이 줄임에서 뺀다(「보고서와 문서의 짜임」).

### 제목 아래 숫자 카드 줄 금지

화면 제목이나 섹션 제목, 히어로, 리드 바로 아래에 주요 숫자를 카드나 칸으로 나눠 나란히 놓지 않는다(테두리, 배경, 그림자, 괘선, 여백 중 무엇으로 나눴든 동일). 문서는 문제와 맥락을 세우는 리드나 실제 내용으로 바로 시작하고 숫자는 결론 문장, 그래프, 표 안에 담는다. 수치 자체가 본론인 경우만 예외다(`ui-design.md` §0의 10번).

### 정렬과 마진

본문, 표, 그림, 카드의 왼쪽 시작선과 오른쪽 끝선을 구역을 넘어가며 맞춘다(오른쪽 끝선은 상자나 괘선으로 끝이 보이는 요소만, 읽기 폭 상한 문단과 매달린 목록 표시는 제외). 아이콘과 글자의 세로 가운데, 나란한 칸의 위쪽 끝, 안쪽 여백 균형, 묶음 안팎 간격을 캡처에서 눈으로 대조한다(`ui-design.md` §4, §5).

### 글자 선택

본문, 코드, 표, 결과 값은 선택 가능하게 둔다. 버튼, 탭, 토글, 컨트롤 바, 캔버스 오버레이 등 조작 요소는 `user-select: none`과 `-webkit-user-select: none`으로 막는다. 화면 전체가 조작 화면인 인터랙티브 페이지는 `body`에서 끄고 읽고 복사할 글만 연다. 눌리는 행의 글이 문서 내용이면 `user-select: none`을 쓰지 않고(전체 선택과 복사 보존) 더블클릭 선택과 끌기 뒤 행 동작만 막는다(`ui-design.md` §0의 11번). `user-select`는 문서 안 `<style data-ui="selection">` 블록 하나에만 적는다.

### 로딩 상태

데이터, 3D와 WebGL, 미디어를 준비하는 페이지는 첫 그리기부터 최종 화면의 틀을 세우고 내용이 들어올 자리에 프리셋 로딩 표현을 둔다. `body`나 좌상단에 「로딩 중」 글자만 찍지 않는다. 실패하면 그 자리에 실패 안내를 띄운다. 응답을 늦춰 로딩 중 화면을 눈으로 확인한다(`ui-design.md` §0의 13번).

### 타이포그래피

한글 문서는 Pretendard Variable을 1순위로 쓰고 시스템 글꼴로 폴백한다.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
```

- 본문 기본 크기는 16px 이상(Index 18px, Apple 17px), 어떤 텍스트도 13px 미만 금지.
- 글자 크기는 프리셋 루트 토큰 블록의 역할 토큰을 `var()`로 쓴다(규칙에 px 새로 작성 금지).
- 한국어 본문과 제목에 `word-break: keep-all`과 `overflow-wrap: anywhere`를 함께 두어 어절 중간 끊김과 칸 넘침을 막는다.
- 큰 제목이 두 줄이면 윗줄을 짧게, 아랫줄을 길게 만든다. 읽기 본문, 표, 캡션의 `line-height`를 구분한다.

### CSS 기준

문서 안 CSS도 소울스트림 웹, kaleidoscope, 블로그, slideshow, html 발행물 번들과 같은 바닥 기준을 따른다(`ui-design` §1).

- 색, 글자 크기와 글꼴, 곡률, 간격 값은 루트 토큰 블록(`:root`, `[data-theme]`과 이를 감싼 `@media`처럼 사용자 정의 속성과 `color-scheme`만 든 블록)에만 적고 규칙과 `@media print`에서는 `var()`로 쓴다.
- 맞는 토큰이 없으면 고른 프리셋의 루트 토큰 블록에 역할 이름(예: `--apple-print-surface`)으로 더한다. 간격은 4px 단계다.
- `user-select`는 `<style data-ui="selection">` 블록 하나에만 적는다(「글자 선택」).
- `outline: none`을 쓰면 같은 문서에 `:focus-visible` 초점 모양(`outline` 또는 `box-shadow`)을 함께 둔다.
- 저장 전 검사해 위반 0을 확인한다.

```bash
python3 $AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/check_doc_css.py <문서.html>
```

- 출력은 걸린 줄(`문서.html:줄: 원문`)과 대체 토큰을 안내한다. `publish.py`는 `data-design` 또는 `data-astryx-theme` 문서 발행 시 같은 검사를 돌려 위반이면 1로 중단한다(프리셋 미표시 문서는 `--css-check`로 강제). `stack-diagram` 등 끼워 넣는 부품 CSS의 위반은 그 스킬에서 고치고 문서 쪽에서 덮어쓰지 않는다.

### 스크롤바

- 페이지 전체 세로 스크롤바를 숨기지 않는다. `html`, `body`, `:root`, `*`에 `scrollbar-width: none`이나 `::-webkit-scrollbar` `display: none` / `width: 0`을 주지 않는다(`publish.py`가 차단).
- Index는 「Index 디자인 시스템」의 「스크롤바」를 따르고, Apple과 Astryx는 브라우저 기본 스크롤바를 둔다.
- 표나 코드의 내부 가로 스크롤 영역은 프리셋 규칙을 따르며, 스크롤바를 숨긴다면 끝 흐림 같은 단서를 둔다.

### 문서 목차의 배치와 스크롤

읽기 중심 보고서와 문서의 사이드 목차 기본값이다(Index 프리셋, 앱 사이드바, 사용자 별도 배치 화면 제외).

- 제목과 소개 다음에 목차와 본문을 같은 레이아웃 행에 두고, 목차 바깥 상단을 첫 본문 구역(목록이면 첫 항목/카드) 상단에 맞춘다.
- 제목이 여러 줄이 되어도 유지되도록 공통 grid 행이나 문서 흐름으로 연결한다. 추정 고정 margin, 좌표 복제, 초기 `fixed` 배치를 쓰지 않는다.
- 목차는 본문과 함께 올라오다가 상단 여백(고정 헤더 있으면 헤더 높이 + 여백)에서 `sticky`로 유지한다. `align-self: start`를 두고 containing block이 전체 본문을 포함해 footer를 침범하지 않게 한다.
- 목차 외곽과 문서 공통 헤더의 왼쪽 기준선, 본문 제목과 본문 시작의 왼쪽선을 일치시킨다. 항목 글자는 시작 방향, 개수는 끝 방향 정렬하고 하위 항목만 들여쓴다.
- 화면 높이를 넘을 때만 목차 높이를 제한하고 내부 세로 스크롤을 허용한다(짧은 목차에 이중 스크롤 금지).
- 모바일 단일 컬럼에서는 제목과 소개, 목차, 본문 순으로 놓고 sticky를 해제한다(긴 목차는 접기 제공).
- 넓은 표는 wrapper 내부에서만 가로 스크롤해 페이지 수평 스크롤을 막는다.
- 네 칸이 넘거나 칸 글이 긴 표는 390px 폭에서 가로로 넘기기 전에 행 이름 칸과 판정(결론) 칸이 함께 보이게 한다(판정 칸을 행 이름 바로 뒤에 두고 행 이름에 `position: sticky; left: 0`, 또는 좁은 폭에서 행별 카드 목록 전환).
- 최초 화면, sticky 도달 전후, 맨 위 복귀, 문서 끝, 긴 제목과 긴 목차, 모바일, 앵커 이동 시 고정 헤더 가림 없음을 검수한다.

이 배치는 사이드 목차를 쓰는 문서 프리셋의 편집 기준이며 Apple 공식 웹 레이아웃 규정으로 표현하지 않는다.

### OG와 unfurl

발행할 HTML에 OG와 Twitter 메타를 넣는다.

```html
<meta property="og:title" content="문서 제목">
<meta property="og:description" content="한 줄 요약">
<meta property="og:type" content="article">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="description" content="한 줄 요약">
```

- `og:url`은 대표 URL이 정해졌을 때만, `og:image`는 실제 공개 이미지가 있을 때만 넣는다.
- `og:url`과 `og:image`는 `https://`로 시작하는 절대 주소로 적는다. 상대 경로면 슬랙과 X의 미리보기에 그림이 뜨지 않는다. `og:image`를 넣으면 `twitter:card`를 `summary_large_image`로 바꾼다.
- 비공개 문서 설명에 민감한 수치나 일정을 쓰지 않고, 검색 비노출 문서는 `noindex, nofollow`를 사용한다.

### 접근성

- `header`, `nav`, `main`, `section`, `details`, `summary`, `table`, `button` 같은 의미 요소를 쓰고 클릭 가능한 `div` 대신 `button` 또는 `a`를 사용한다.
- 키보드 focus를 시각적으로 표시하고, 색만으로 상태를 구분하지 않는다.
- SVG에는 `role="img"`와 접근 가능한 `title`, `description`을 둔다.
- reduced motion, reduced transparency, increased contrast, forced colors를 처리하며, 고급 효과 미지원 환경에도 불투명 표면과 읽을 수 있는 대비를 유지한다.

### 다이어그램

선택한 프리셋 토큰의 SVG 또는 HTML/CSS 시각 요소로 만든다. 섹션마다 정보 모양을 먼저 정해 아래 카탈로그에서 표현을 고른다.

```link
include: info-shape
```

흐름도, 상태 전이, 시퀀스, ER, 막대와 선과 도넛 차트는 자동 배치로 받아 프리셋 토큰을 입힌다.

```link
call: diagram-autolayout
when: 흐름도, 상태 전이, 시퀀스, ER, 막대나 선이나 도넛 차트를 넣을 때
```

기술 스택과 시스템 구성도를 공식 로고로 보일 때는 JSON 명세로 그림을 받는다.

```link
call: stack-diagram
when: 기술 스택이나 시스템 구성도를 로고와 함께 그릴 때
```

금지: ASCII art, Mermaid source 코드블록 노출, 들여쓰기와 화살표만의 텍스트 다이어그램, 선택하지 않은 디자인 시스템의 색/surface/badge 혼입.

### 움직임과 인터랙션

- 비교, 상태 변화, 순서, 구조, 수치 변화를 조작과 움직임으로 보여 줄 때는 새로 짜기 전에 아래 웹 UI 모션 카탈로그에서 예제를 찾아 「코드 받는 법」과 「정적 HTML로 옮길 때」에 따라 React 없이 옮긴다.
- 움직임의 성격, 색, 모서리, 그림자는 선택한 프리셋을 따르고 데모 색을 그대로 쓰지 않는다. 정적 보고서에 장식용 움직임을 더하지 않는다.
- `prefers-reduced-motion`과 키보드 조작을 유지한다.
- 보고서나 랜딩 대신 16:9 전체화면 모션 슬라이드나 MP4 렌더링 가능한 모션 그래픽 발표물을 만들 때는 `motion-graphics`를 호출하고, 일반 HTML 제작에서 모션 슬라이드 스타일과 장면 전환 패턴을 참고할 때는 아래 모션 슬라이드 카탈로그를 펼친다.

```link
pick: catalog
axis: [web.motion]
optional: true
note: 조작이나 움직임으로 정보를 보여 줄 때만
```

```link
call: motion-graphics
when: 보고서나 랜딩 대신 16:9 전체화면 모션 슬라이드나 모션 그래픽 발표물을 만들 때
```

```link
pick: catalog
axis: [motion.slides]
optional: true
note: HTML 제작에서 모션 슬라이드 스타일이나 장면 전환 패턴을 참고할 때만
```

### 그림의 배색과 조명

- 페이지 바탕, 글자, 표, 버튼, 배지, 강조색과 다이어그램은 선택한 프리셋 토큰만 쓴다(배색 카탈로그의 색으로 프리셋 토큰 덧칠 금지).
- 프리셋이 색을 정하지 않는 콘텐츠 그림(생성 이미지, 일러스트성 SVG, 캔버스/WebGL 장면)은 아래 배색 카탈로그에서 고른 팔레트 안에서 그리고, 위에 글자를 얹으면 대비를 확인한다.
- 장면에 광원과 그림자가 있으면 아래 조명 카탈로그의 용어로 광원 방향과 배치를 정한다.
- 외부 이미지 없는 그레인 그라디언트 표지 카드, 히어로 배너, 카드 월은 `grain-gradient-card`의 다섯 규약과 `$AGENT_COMMON_FILES_DIR/skills/grain-gradient-card/references/grain-gradient-card-wall.html` 템플릿을 따른다.
- 기계 장치나 하드웨어의 단면 절개, 폭발 분해 인터랙티브 3D 기구학 워크벤치 HTML은 `teardown` 스킬을 따른다.
- 프롬프트나 그래픽 기법 실험 쇼케이스 리포트 하단에는 위임 프롬프트 템플릿(복사 버튼 포함), 핵심 구현 스크립트, 자주 빠지는 함정 안내를 둔다(`grain-gradient-card` 「프롬프트 및 기법 실험 리포트의 하단 가이드 구성 규약」).
- 이미지 생성은 `gpt-image-gen` 「프롬프트에 색과 빛 지정」을 따르고, 소울스트림 제품 화면 색은 `ui-design.md` 토큰이 정한다.

```link
pick: catalog
axis: [color.palette]
optional: true
note: 프리셋이 색을 정하지 않는 콘텐츠 그림이 들어갈 때만
```

```link
pick: catalog
axis: [light.setup]
optional: true
note: 콘텐츠 그림에 광원과 그림자가 있을 때만
```

```link
call: grain-gradient-card
when: 외부 이미지 없이 그레인 그라디언트 표지 카드, 히어로 배너, 카드 월을 만들 때
```

```link
call: teardown
when: 기계나 하드웨어의 작동 원리를 단면 절개와 폭발 분해가 가능한 인터랙티브 3D 기구학 시뮬레이터로 만들 때
```



## React 또는 빌드 가능한 앱

Apple 프리셋의 웹 구현을 Apple 네이티브 프레임워크나 공식 Apple 웹 컴포넌트라고 주장하지 않고 웹 번역(system font, CSS, Pointer Events, Web Animations 또는 spring library)임을 명확히 한다. Astryx 프리셋은 실제 Astryx 패키지와 공식 CLI를 사용한다.

## 정적 HTML 절차

1. 새 문서인지 기존 문서 보강인지 확인하고 스타일(Index, Apple, Astryx)을 확정한다.
2. `html-design-preset`에서 선택한 디자인 시스템과 정적 HTML 샘플만 읽어 token-first 구조를 복사하고 루트 스타일 식별자를 기록한다.
3. 폰트, 최소 글자 크기, 제목 줄바꿈, 고정/스크롤 영역, light/dark 및 접근성 fallback, OG 메타를 구성한다.
4. 보고서와 문서면 「보고서와 문서의 짜임」대로 도입과 본문 장을 먼저 세운다. 다시 내는 판도 처음부터 짠다.
5. 시각 요소와 UI 구성 중심으로 정보를 배치하고 불필요한 설명 텍스트를 덜어낸다(도식은 「다이어그램」, 움직임은 「움직임과 인터랙션」, 그림은 「그림의 배색과 조명」).
6. 모바일 레이아웃, 키보드 탐색, 정렬과 마진, 글자 선택, 로딩 중 화면을 확인하고 「CSS 기준」 검사를 통과시킨다. 보고서와 문서는 「도입만 읽고 이해되는가」도 통과시킨다.
   - **비공개 HTML 보고서와 프로토타입 목업 경량 패스**: 디렉터 혼자 내부 열람하는 간단한 비공개 HTML 보고서(조사 요약, 갱신 계획서, 비교표 등)나 빠른 확인용 프로토타입 목업은 `proportional-engineering.md` 「프로토타입과 비공개 HTML 보고서 경량 검증 기준」에 따라 다중 뷰포트(1440, 1024, 390, 320px) 전수 캡처, 세라피엘 전문 검수, 다회차 윤문, 조사와 초안과 HTML 제작 직렬 세션 분할을 생략한다. 금지 표기(롱 하이픈, 중간 점, 금지 동사) 자동 점검과 「CSS 기준」 확인, 비공개 발행 후 HTTP 200과 무결성 확인(필요 시 대표 1컷 스모크 확인)만으로 빠르게 마친다. 대외 공개 HTML, 외부 공유 문서, 글쓰기가 본론인 서재와 블로그 글 및 다이제스트 포스트는 기존 절차를 유지한다.
7. `.local/artifacts/` 또는 `.local/tmp/`에 저장하고, URL 공유가 필요하면 `html-publish`로 발행한다.



## 금지

- Index, Apple, Astryx 혼합, 사용자가 말하지 않은 새 문서에 Apple이나 Astryx 적용(문서 성격을 보고 고르는 것 포함), 발행 직전 다른 프리셋 교정 금지.
- 보고서를 결론 숫자나 요약 표만으로 시작하거나 직전 대화의 후속편으로 쓰기 금지(「보고서와 문서의 짜임」).
- Index나 Astryx를 Apple material이나 사이드 목차로 덮어쓰기, Apple 프리셋을 흰 카드+파란 버튼으로 축소하기 금지.
- Index에 그림자, 둥근 모서리, 펼침 아이콘, 모두 펼치기 단추, 사이드 목차 추가 금지.
- gesture-driven 또는 spring interaction을 interrupt 불가능한 고정 keyframe으로 구현 금지.
- `awesome-design-md` 탐색/클론 및 `$AGENT_COMMON_FILES_DIR/skills/html-make/scripts/pick_style.py` 호출 금지.

## 완료 보고

1. 선택한 프리셋 및 출처(사용자 명시 또는 기본값)
2. 파일 저장 경로
3. light, dark와 접근성 fallback 확인 결과
4. 발행했다면 URL과 공개 여부
5. 참고한 크롬 구현 가이드 id(찾았을 때)

