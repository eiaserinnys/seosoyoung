---
title: html-diagram
description: '분기·흐름(스토리 분기, 워크플로우, 상태 머신)을 좌측 SVG+우측 상세 패널의 인터랙티브 HTML로 시각화한다. "플로우
  다이어그램", "분기 흐름도" 요청 시 사용. html-publish로 URL 공유 가능.

  '
tags:
- skill
- common-skill
- html-diagram
- apple
- astryx
- skill-body
- index
- design-preset
source_path: skills/html-diagram
id: pub_937dc8a88b0d
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.948Z'
---

# html-diagram

좌측 SVG 다이어그램 + 우측 상세 패널 스플릿 레이아웃의 인터랙티브 플로우 다이어그램 단일 HTML을 생성한다.

## 언제 사용하는가

- 분기가 있는 흐름(스토리, 워크플로우, 의사결정)을 보이고 노드별 상세 탐색, 경로별 비교 필터, 조건부 뱃지가 필요할 때.
- 일반 문서/랜딩은 `html-make`, 상세 패널과 경로 필터가 불필요한 정적 도식은 `diagram-autolayout`, 공식 로고 기술 스택/구성도는 `stack-diagram`을 쓴다.

```link
call: diagram-autolayout
when: 상세 패널과 경로 필터가 필요 없는 정적 도식일 때
```

```link
call: stack-diagram
when: 공식 로고가 들어가는 기술 스택이나 시스템 구성도일 때
```

## 디자인 프리셋

호출한 `html-make` 문서의 선택을 이어받으며, 독립 실행 미지정 기본은 `Index`, 기존 문서 보강은 기존 스타일을 보존한다. 루트에 `data-design="index|apple|astryx"`를 기록하고 혼합하지 않는다.

노드, 연결선, 경로 색은 프리셋 토큰만 쓴다(`color-palette`로 프리셋 색 대체 금지). 다이어그램 안 일러스트/생성 이미지의 배색과 조명은 아래를 따른다.

```link
call: html-make
when: 다이어그램 안에 일러스트성 그림이나 생성 이미지를 넣을 때
note: 「그림의 배색과 조명」
```

## 표준 산출물과 핵심 구조

- 산출물: `.local/tmp/{slug}.html` 또는 `.local/artifacts/flow/{slug}.html` (외부 리소스 없이 compact JSON 임베드).
- 레이아웃: 좌측 SVG 다이어그램(`flex: 7`, 노드 `280x72`, 분기 카드 동일 규격, 세로 드래그 스크롤) + 스플리터 드래그(7:3 기본) + 우측 상세 패널(`flex: 3`, 언어 토글, 경로 필터, 조건 뱃지).
- 언어/모드 토글은 SVG 텍스트(`data-kr`/`data-en`)와 JS 상세 패널을 동시에 전환한다.

## 워크플로우

### 1단계: 데이터 수집

원본 소스(YAML/JSON/DB/마크다운)를 파싱해 `.local/tmp/{slug}-data.json`으로 모은 뒤 compact JSON으로 임베드한다(`references/data-extract.md`).

### 2단계: SVG 다이어그램 배치

선택한 프리셋의 디자인 시스템과 정적 HTML 샘플만 읽는다.

```link
include: html-design-preset
```

- **Index(기본)**: CSS 변수(`--bg`, `--bg-2`, `--ink`, `--ink-2`, `--rule`, `--rule-strong`, `--accent`, `--accent-soft`)만 사용(HEX 하드코딩 금지). 직각 노드(`rx="0"`, 그림자 없음): 일반 `fill="var(--bg)" stroke="var(--rule-strong)"`, 강조 `fill="var(--accent-soft)" stroke="var(--accent)"`, 지연/선택 분기 `stroke="var(--ink-2)" stroke-dasharray="3,3"`. 글꼴은 `var(--sans)`(Pretendard Variable)와 `var(--mono)`(IBM Plex Mono).
- **Apple**: `references/apple-design.md` 보조 CSS 수치(`rx="10"` 등) 참고.
- 공통: 노드 우측 텍스트 여백 12px 이상 확보, 모든 텍스트 13px 이상. 경로 분기는 `data-variant` 속성 부여:

```html
<g class="node-group" data-node="node_id" data-variant="pathA" onclick="selectNode(this)">
  <rect width="280" height="72" rx="0" />
  <text data-kr="..." data-en="...">...</text>
</g>
```

### 2.5단계: 배치 검증 (Overlap Check)

인터랙션 작성 전에 모든 노드 쌍 바운딩 박스 `(x, y, w, h)`로 겹침 0건을 검증한다:

```text
겹침 = (A.x < B.x + B.w + MIN_H_GAP) && (B.x < A.x + A.w + MIN_H_GAP) &&
       (A.y < B.y + B.h + MIN_V_GAP) && (B.y < A.y + A.h + MIN_V_GAP)
```

- `MIN_H_GAP = 16px`, `MIN_V_GAP = 24px`, 분기점 -> 자식 간격 `36px` 이상.
- 연결선(`<path>`)이 타 노드 박스를 관통하면 경유점(waypoint)으로 우회한다(복잡한 경우 `.local/tmp/{slug}-layout.md` 보존).

### 3단계: 인터랙션 구현

클릭 `selectNode(el)` -> `renderDetail(nodeId, variant)`, `PATH_FILTERS` 객체 기반 경로 필터, 조건부 뱃지(진입 경로 `pathA/B/C`와 플래그 조건부 필드 분리), 언어/모드 토글, 스플리터/세로 드래그 스크롤, 선택 로그인 오버레이(`references/html-structure.md`).

### 4단계: 배포

`html-publish`로 발행한다(민감 정보 포함 시 내부 로그인 게이트 적용).



```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/publish.py" \
  --title "{작업 이름}" --file "/absolute/path/to/{slug}.html"
```

## 흔한 실수

- 분기 카드 크기 변경(규격 통일 위반), 토글 시 SVG/상세 패널 한쪽 누락, 경로 필터를 노드에 하드코딩(`PATH_FILTERS`로 집중), 경로 분기와 조건부 분기 혼용, HTML을 `.local/tmp/` 밖 git 추적 경로에 저장(원본 분석 자료만 `.local/artifacts/analysis/`), 13px 미만 글자.

## 참조 파일

- `references/apple-design.md`: Apple 프리셋 보조 CSS 값(정본은 `html-design-preset` Apple 샤드)
- `references/data-extract.md`: 소스 파싱 -> compact JSON 임베드 패턴
- `references/html-structure.md`: 인터랙션/로그인 게이트 구현 패턴

