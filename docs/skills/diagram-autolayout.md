---
title: diagram-autolayout
description: 'HTML 문서에 넣을 흐름도, 상태 전이, 스테이트차트(겹친 상위 상태, 병렬 영역, 결함 표시), 시퀀스, ER, 막대와
  선과 도넛 차트를 손으로 좌표를 잡지 않고 answer-me-with-html(MIT)의 am CLI와 dagre가 자동 배치한 SVG로 받아
  html-make에서 고른 프리셋(Index, Apple, Astryx) 토큰으로 입힌다. html-make 문서에 도식이나 차트가 들어갈 때,
  「흐름도 그려줘」, 「구조도」, 「시퀀스 다이어그램」, 「ER」, 「차트」, 「스테이트차트를 문서에 넣어」, statechart나 stateDiagram
  원본을 발행 문서용 그림으로 그릴 때 사용한다. 노드를 눌러 상세를 보는 인터랙티브 분기 흐름은 html-diagram이고, 카드와 PR용 PNG
  렌더는 statechart 스킬의 Pele다.

  '
tags:
- skill
- common-skill
- diagram-autolayout
- skill-body
source_path: skills/diagram-autolayout
id: pub_875729a5aa6f
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.199Z'
---

# diagram-autolayout

흐름도, 시퀀스, ER, 차트, 스테이트차트를 Markdown 초안 블록으로 적으면 스크립트가 노드 크기, 좌표, 화살표 경로를 계산한 무색 SVG를 생성한다. 선택한 프리셋 토큰을 CSS 변수로 입혀 프리셋 도식으로 완성한다. 정보별 도식 선택은 `html-make`의 `info-shape`가 정한다.

## 대상과 경계

- **대상**: `html-make` Index, Apple, Astryx 문서의 정적 도식(`flow`, `sequence`, `er`, `chart`의 `bar`/`line`/`pie`, `statechart`의 겹친 상위 상태와 병렬 영역).
- **상태 그림 선택**: 한 겹 단일 영역이면 `flow`, 중첩 상위 상태나 병렬 영역(둘 이상), 시작과 끝이 필요하면 `statechart`(`statechart` 스킬 정본).
- **비대상**: 클릭 상세 패널 인터랙티브 분기 흐름(`html-diagram`), 공식 로고 시스템 구성도(`stack-diagram`), 트리/타임라인/한도 막대/수치 칸/표(프리셋 HTML 직접 작성), 소울스트림 제품 화면.
- `am`의 자체 페이지(`sheet`, `doc`)와 테마(`blueprint`, `shadcn`, `paper`)는 사용하지 않는다.

## 자산

경로 기준: `$AGENT_COMMON_FILES_DIR/skills/diagram-autolayout/`.

| 파일 | 쓰임 |
|---|---|
| `scripts/am_svg.py` | 초안을 받아 SVG, 숫자 표(`.table.html`), 단일 계열 비음수 막대 조각(`.bars.html`), `manifest.json` 생성 |
| `scripts/statechart_svg.mjs` | `statechart` 블록 렌더러(`am_svg.py`가 내부 호출) |
| `assets/am-diagram.css` | `.am-svg` 범위 도식 스타일(머리 출처와 MIT 저작권 주석 유지 필수) |
| `assets/am-statechart.css` | 스테이트차트 규칙(스테이트차트가 있을 때만 인라인) |
| `assets/am-bars.css` | 막대 조각(`.bars.html`) 규칙(막대 조각이 있을 때만 인라인; 480px 미만 2줄 전환) |
| `assets/preset-index.css`, `preset-apple.css`, `preset-astryx.css` | 프리셋 토큰을 도식 변수로 매핑 |
| `assets/am-overflow-focus.js` | 감싸개(`.am-svg`, `.table-scroll`)가 실제 넘칠 때만 `tabindex="0"` 부여(CSS와 함께 인라인) |
| `tests/visual/preview.py` | 라이트, 다크, 좁은 폭 캡처 및 `--contrast` 대비 측정 |
| `tests/visual/statechart-marks.md`, `delta-marks.md` | 결함/변경 표시 대비 검증용 견본 |
| `vendor/answer-me-with-html/` | 미수정 `am.mjs`(v0.5.10), LICENSE, NOTICE |

Node 20+ 필요. `flow`/`sequence`/`er`/`chart`는 무의존(`am.mjs` 단일 파일), `statechart`는 최초 실행 시 `@dagrejs/dagre@3.1.1`(MIT)을 `$HOME/.cache/diagram-autolayout-dagre`(`AM_STATECHART_DAGRE_DIR`로 변경 가능)에 1회 설치한다.

## 절차

1. **초안 작성**: `.local/tmp/<작업>/`에 Markdown 파일을 만들고 도식마다 `## 제목` 아래 블록 하나를 둔다(제목은 manifest `title`로만 사용).
2. **SVG 생성**:
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/diagram-autolayout/scripts/am_svg.py" <초안.md 또는 스테이트차트.mmd> --out-dir <출력 폴더>
   ```
   - stdin은 `-`, 한 페이지에 초안을 둘 이상 합칠 때는 화살표 마커 id 충돌 방지를 위해 `--prefix`를 다르게 지정한다.
   - `✗ L<줄>` 오류 시 SVG가 생성되지 않으므로 수정 후 재실행한다. `! L<줄>`은 층을 건너는 화살표를 상위 상태끼리 이어 그린 경고다.
   - 산출물: `NN-<패널>-<종류>.svg`, chart 숫자 표 `NN-....table.html`, 단일 계열 비음수 막대 조각 `NN-....bars.html`(해당 없으면 manifest `bars: null`), `manifest.json`.
3. **페이지 삽입**:
   - `<style>`에 `am-diagram.css` -> (필요 시) `am-statechart.css`, `am-bars.css` -> `preset-<프리셋>.css` 순으로 인라인한다. `am-diagram.css` 머리 저작권 주석을 지우지 않는다.
   - 도식마다 `am-svg` 감싸개(`<figure class="am-svg" role="region" aria-label="<제목>">`, Index는 `<div class="table-scroll am-svg" role="region" aria-label="<제목>">`)에 SVG 원문을 넣는다. 정적 `tabindex="0"` 대신 `am-overflow-focus.js`를 인라인한다.
   - Index 단일 계열 비음수 `chart bar`는 SVG 대신 `.bars.html`을 `<figure>`에 바로 넣는다(`.table-scroll.am-svg` 및 별도 숫자 표 불필요).
   - SVG의 `width`/`height`(viewBox 1.3배 고정 -> 최소 글자 13px, 노드 약 17px), `role="img"`, `<title>`을 수정하거나 삭제하지 않는다. 좁은 칸에서는 감싸개 안 가로 넘김으로 대응한다.
   - `chart`에는 `.table.html` 기반 숫자 표를 반드시 병기한다(Index는 펼친 표, 그 외는 `details` 허용).
   - 스테이트차트 결함 표시 사용 시 색 이름과 상태 이름을 적은 범례 문장을 본문에 둔다.
4. **시각 확인**:
   ```bash
   python3 -P "$AGENT_COMMON_FILES_DIR/skills/diagram-autolayout/tests/visual/preview.py" <출력 폴더> --preset index --shots <캡처 폴더> --each
   ```
   Chromium 무거운 작업 규칙(`hub-node`는 `heavy_verify.py` 러너)을 따른다. 라이트, 다크, 390px 좁은 폭에서 가로 넘침, 최소 글자 13px, 선-글자 겹침을 확인하고 과밀하면 어구 축약, 방향 전환(`LR`/`TB`), 도식 분할로 재추출한다.

## 초안 문법

전체 문법 조회: `AM_NO_UPDATE_CHECK=1 node "$AGENT_COMMON_FILES_DIR/skills/diagram-autolayout/vendor/answer-me-with-html/am.mjs" help <flow|sequence|er|chart>`.

| 블록 | 핵심 문법 |
|---|---|
| `flow [TB\|LR\|BT\|RL]` | `->` 실선, `-->` 점선, `: 라벨`, `A -> B & C` 갈래, `(둥근 끝)`, `{마름모?}`, `[(원통)]`, `*` 강조, `group 이름: A, B`. 노드 ID 없이 글자 그대로 참조 |
| `sequence [num]` | `A -> B: 요청`, `B --> A: 응답`, `note A, B: 메모`, `== 단계 ==`, `participants: A, B` |
| `er [LR]` | 0칸 개체, 들여쓴 `이름 [형] [PK\|FK\|UK]`, `칸 FK -> 개체`, `A 1--* B: 라벨`(1, 0..1, *, 1..*) |
| `chart bar [horizontal]\|line\|pie [unit=..]` | 첫 줄 `\| 계열1 \| 계열2`(복수 계열 필수), `라벨 \| 12 \| 40`, `*` 강조 행(숫자 쉼표 금지) |
| `statechart` | Mermaid `stateDiagram-v2` 원문(아래 「스테이트차트 블록」) |

````markdown
## 배포 흐름
```flow LR
(커밋) -> 빌드 -> {테스트 통과?}
{테스트 통과?} -> *배포: 예
{테스트 통과?} --> 수정: 아니오
group 서버: 빌드, 배포
```
````

- **변경 표시(`flow`, `er`, `statechart`)**: 줄 앞에 `+ `(더함), `- `(뺌, 테두리/선 흐림+글자 취소선, 글자 불투명 유지), `~ `(바뀜). 연결 라벨/방향 변경은 옛 줄 `-`, 새 줄 `+`로 적는다(`statechart` 화살표 줄에 `~` 금지). `- `로 시작하는 `flow` 이름은 `[- 이름]`으로 감싼다.
- 실제 수치가 없으면 `chart` 금지(`info-shape` 「고르는 규칙」).
- 한국어 그대로 작성하며 `am`의 영어/중국어 작문 점검(STE) 경고는 무시한다(문장 검사는 `sentence-gate` 정본).

### 스테이트차트 블록

`statechart` 3절 Mermaid 부분집합(`statechart` 블록, `stateDiagram` 시작 `mermaid` 블록, `.mmd` 파일 직접 입력)을 받는다.

| 문법 | 렌더 결과 |
|---|---|
| `state "이름" as ID { ... }` | 중첩 상위 상태(겹마다 바탕 짙어짐, 4겹 상한) |
| `ID: 이름`, `state "이름" as ID` | 상태 하나 |
| `--` | 병렬 영역(점선 구분, 칸 폭 초과 시 세로 적층) |
| `direction TB\|LR\|BT\|RL` | 블록 방향(생략 시 바깥 블록 상속) |
| `A --> B: 사건 [조건] / 할 일` | 전이 화살표(긴 라벨은 조건/할 일 앞 줄바꿈), `A --> A` 제자리 고리 |
| `[*] --> A`, `A --> [*]` | 시작점(채운 원)과 끝 상태(겹원) |
| `class A,B breaks` | 결함 표시(`breaks` 빨강, `mayBreak` 주황, `bugPath` 굵은 테두리) |
| 라벨 끝 `(어긋남 N)` | 빨간 굵은 결함 화살표 표지 |
| 줄 앞 `+ `, `- `, `~ ` | 더함/뺌/바뀜(`~`는 상태/상위 상태만, 화살표 줄 오류) |

- 화살표는 두 상태를 선언한 블록 안에 적는다(층을 건너면 상위 상태끼리 잇고 `! L<줄>`, 다른 병렬 영역 간 화살표는 오류).
- `classDef`는 무시(프리셋 색 사용), 노트/포크/조인/선택/히스토리 상태는 오류다. 한 장 화살표는 20개 안팎(`statechart` 2절).
- Index 본문 칸은 1280px 창 908px(1024px 652px, 모바일 ~350px)이므로 `manifest.json` `width <= 908`을 목표로 한다. 폭 초과 시 병렬 영역/상위 상태 분할, 상위 상태 제자리 화살표의 본문 이동, 긴 `LR` 사슬의 `direction TB` 전환을 적용하고, 불가피하게 넘는 그림은 문서에 한 번만 둔다.
- 결함/변경 표시 글자는 가장 짙은 상자 바탕에서도 4.5:1 이상이어야 한다. 표시 규칙을 바꾸면 `statechart-marks.md`와 `delta-marks.md`로 `preview.py --contrast`를 돌려 3프리셋 x 라이트/다크 6조합 모두 `0 kinds below 4.5:1`을 확인한다.

## 프리셋별로 달라지는 것

| 항목 | Index | Apple | Astryx |
|---|---|---|---|
| 노드 모서리 | 0(도형 제외) | `--apple-radius-control` | `--radius-small` |
| 선 | 1px 먹선, 묶음 모서리 0 | separator | border, 보조 글자색 |
| 강조(`*`)와 더함(`+`) | 장부 초록 | 강조 파랑 | 강조색 |
| 차트 계열 | 초록, 먹, 회색(최대 3) | 강조, 라벨, 보조 라벨 | 강조, 본문, 보조 |
| 상위 상태 상자 | 괘선 테두리, 모서리 0 | separator, 12px | border, `--radius-container` |
| 결함 빨강/주황 | `#D4372C`, `#D9822B` | `#ff3b30`, `#ff9500` | `#d92d20`, `#e8730c` |

정본은 `assets/preset-*.css`다(페이지에서 덮어쓰지 않고 공통 파일 수정). `bugPath`는 본문 글자색 굵은 테두리를 쓴다. Index의 1:1/범례형 규칙은 손으로 그린 구성비 막대용이며, 자동 배치 도식은 단일 계열 막대(`.bars.html`) 외에는 1.3배 고정+감싸개 가로 넘김을 유지한다.

## 하지 않는 것

- `am`의 HTML 페이지 출력 발행, `Reply`/`Remark`/`ask`/`video`/`serve`/`config`/`theme` 명령 사용 금지.
- 갱신 확인 활성화 금지(`AM_NO_UPDATE_CHECK=1` 필수, 미설정 시 detached 자식 생성).
- `vendor/` 및 `am-diagram.css` 수동 수정 금지(업스트림 갱신 시 파일 셋 교체 후 `scripts/build_css.py` 실행 및 NOTICE 버전/sha256 갱신; 커스텀 규칙은 `build_css.py`의 `MARKED_TEXT`, `PRINT` 상수에 두고 `am-statechart.css`만 수동 관리).
- 스테이트차트를 `flow`의 `group`으로 흉내 내지 않는다.

## 출처와 라이선스

- 도식 엔진: `answer-me-with-html` v0.5.10(commit `8a39c96`) `am.mjs` (MIT, `vendor/answer-me-with-html/NOTICE.md`; 번들 내 marked/@dagrejs/dagre/temml MIT, Bangers SIL OFL 1.1). `assets/am-diagram.css` 삽입 시 머리 저작권 주석 유지.
- 스테이트차트 배치: `@dagrejs/dagre` 3.1.1 (MIT, 캐시 설치), 중첩 SVG 출력은 `scripts/statechart_svg.mjs`(`NOTICE.md` 고지).

