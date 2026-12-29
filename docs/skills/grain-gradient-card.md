---
title: grain-gradient-card
description: '외부 이미지나 라이브러리 없이 순수 HTML, CSS, 오프스크린 Canvas 물리 픽셀 DPR 그레인 노이즈, 흰색 0.8px
  SVG 세선 문양, 스프링 호버 패럴랙스로 소프트 그레인 그라디언트 카드와 표지 월을 제작한다. "그레인 그라디언트 카드", "ElevenLabs
  스타일 표지", "노이즈 그라디언트 히어로/카드 월" 요청이나 HTML 발행 페이지의 표지·섹션 카드를 만들 때 사용한다.

  '
tags:
- skill
- common-skill
- grain-gradient-card
- skill-body
source_path: skills/grain-gradient-card
id: pub_85850861b138
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.800Z'
---

# grain-gradient-card

외부 이미지나 라이브러리 없이 순수 HTML, CSS, 오프스크린 Canvas 물리 픽셀 DPR 그레인 노이즈, 흰색 0.8px SVG 세선 문양, 스프링 호버 패럴랙스로 소프트 그레인 그라디언트 표지 카드와 카드 월을 제작한다.

## 쓰는 곳과 쓰지 않는 곳

- **쓴다**: `html-make` 발행 페이지의 표지 카드, 섹션 히어로 배너, 주제/기능 소개 카드 월.
- **쓰지 않는다**: 소울스트림 웹/앱 제품 화면(`ui-design.md` 정본), `Index`/`Apple`/`Astryx` 문서 전체 골격/표/목차 대체(프리셋 골격을 유지하고 섹션 안 시각 무대에만 배치).

## 정본 템플릿과 레퍼런스

- 레퍼런스 이미지: `$AGENT_COMMON_FILES_DIR/skills/grain-gradient-card/references/ref-ianneo-card-wall.jpg`
- 단독 HTML/CSS/JS 정본 템플릿: `$AGENT_COMMON_FILES_DIR/skills/grain-gradient-card/references/grain-gradient-card-wall.html`

## 다섯 가지 제작 규약

### 1. 카드 프레임과 중앙 표제 타이포그래피

- `.grain-card`: `aspect-ratio: 1 / 1`(또는 지정 비율), `border-radius: 20px`, `overflow: hidden`, `isolation: isolate`, `container-type: inline-size`.
- `::after`: `box-shadow: inset 0 0 0 0.5px rgb(0 0 0 / 15%)`(다크 모드 `rgb(255 255 255 / 16%)`)로 0.5px 안쪽 테두리.
- `.card-title`: `max(14px, 8cqi)`, `font-weight: 400`, `letter-spacing: -0.018em`, `line-height: 1.16`, `#FFFFFF`, `<span>` 두 줄 정중앙 배치.

### 2. 명도 배분과 인접 색상환 팔레트

- `.card-base`: 위쪽은 밝고 차갑고 아래쪽은 어둡고 따뜻한 `linear-gradient(180deg, ...)`.
- `.card-blob`: 카드 크기 78% 방사형 색덩어리 4개를 모서리/외곽(`inset: -18%`)에 두고 `filter: blur(26px) saturate(112%)`.
- 보색 직접 혼합(회갈색 탁함) 금지, **인접색**만 조합한다. 여섯 팔레트 밖의 새 배색은 아래 카탈로그에서 고른다.

```link
pick: catalog
axis: [color.palette]
optional: true
note: 아래 여섯 팔레트 밖의 새 배색이 필요할 때만
```

| 팔레트 | 색조 흐름 | 상단 -> 중단 -> 하단 바탕 | 방사형 색덩어리 4개 (좌상, 우상, 좌하, 우하) | 기본 문양 |
|---|---|---|---|---|
| 01 | 보라분홍 -> 오렌지골드 | `#9BA5E0` -> `#A37B9B` -> `#E57445` | `#879BE8`, `#E09EC5`, `#DF4D3C`, `#F7AC44` | 없음 (순수 그레인) |
| 02 | 회청색 -> 짙은 갈색 | `#7D97A7` -> `#9D7F6B` -> `#341307` | `#6B899C`, `#E8BE82`, `#C95224`, `#220902` | `rays` (36방향) |
| 03 | 안개 파랑 -> 심해 파랑 | `#C7D6E2` -> `#638F96` -> `#0D2D3B` | `#D4E1EB`, `#7EB5A7`, `#225D72`, `#08202B` | `contours` (15중 링) |
| 04 | 안개 파랑 -> 먹색 초록 | `#BCCAD3` -> `#6E8361` -> `#13260E` | `#C8D5DE`, `#9AA35C`, `#496943`, `#0C1C08` | `waves` (19줄 사인파) |
| 05 | 라벤더 -> 심야 보라 | `#ABAED8` -> `#865B93` -> `#1D0B2B` | `#9EA3D6`, `#EC8EBC`, `#4D2268`, `#150620` | `dots` (16x16 격자) |
| 06 | 스카이 그레이 -> 녹슨 붉은색 | `#CCD6DF` -> `#A87B69` -> `#6B2313` | `#C4D0DB`, `#FAD1A7`, `#DE5538`, `#561A0D` | `lenses` (4x4 열 교차) |

### 3. 오프스크린 Canvas 물리 픽셀 DPR 그레인 노이즈

SVG `feTurbulence`나 고정 크기 이미지 대신 오프스크린 `<canvas width="128" height="128">` 무작위 회색조(`R=G=B=0..255, A=255`) 타일을 Data URL로 만들고 `background-size`를 `(128 / devicePixelRatio).toFixed(3) + "px"`, `image-rendering: pixelated`, `mix-blend-mode: overlay`, `opacity: 0.40`으로 적용한다.

```javascript
function applyPhysicalGrain(root = document.documentElement) {
  const size = 128;
  const dpr = Math.max(1, window.devicePixelRatio || 1);
  const canvas = document.createElement("canvas");
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const imgData = ctx.createImageData(size, size);
  const data = imgData.data;
  let seed = 0x6D2B79F5;
  function nextRand() {
    seed |= 0;
    seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  for (let i = 0; i < data.length; i += 4) {
    const v = Math.floor(nextRand() * 256);
    data[i] = data[i + 1] = data[i + 2] = v;
    data[i + 3] = 255;
  }
  ctx.putImageData(imgData, 0, 0);
  root.style.setProperty("--grain-url", `url("${canvas.toDataURL("image/png")}")`);
  root.style.setProperty("--card-grain-tile-size", `${(size / dpr).toFixed(3)}px`);
}
```

### 4. 두께 0.8px 흰색 SVG 세선 문양과 중앙 방사형 마스크

- `.card-pattern`: `viewBox="0 0 400 400"`, `stroke: #FFFFFF`, `stroke-width: 0.8px`, `fill: none`, `opacity: 0.32`.
- 중앙 표제 보호 마스크: `mask-image: radial-gradient(circle at 50% 50%, transparent 0%, transparent 18%, rgb(0 0 0 / 35%) 34%, #000 52%, #000 100%)`.
- 5개 빌더(`buildRays`, `buildContours`, `buildWaves`, `buildDots`, `buildLenses`)는 정본 템플릿 `grain-gradient-card-wall.html`에서 그대로 복사한다.

### 5. 저속 부유 애니메이션과 스프링 호버 패럴랙스

- 평상시 4개 색덩어리에 21~28초 서로 다른 주기의 `@keyframes` 부유 애니메이션 적용.
- 호버 시 고정 CSS transition 대신 **강성 `70`, 감쇠비 `0.86`**(`damping = 2 * 0.86 * Math.sqrt(70)`) 2차 스프링을 `requestAnimationFrame`으로 적분한다:
  - `.card-blobs`: 커서 방향 최대 `+28px`
  - `.card-pattern`: 커서 반대 방향 최대 `-14px`
  - `.card-glow`: 커서 위치 흰색 방사형 빛 `opacity: 0.26`
  - `.card-grain`: 좌표 고정 `0px`
- `@media (prefers-reduced-motion: reduce)`에서는 부유와 스프링 이동을 모두 중단한다.

## 프롬프트 및 기법 실험 리포트의 하단 가이드 구성 규약

프롬프트나 그래픽 기법을 실험/해설하는 HTML 리포트의 마지막 섹션에는 `.code-ledger` + `.copy-button`으로 아래 셋을 함께 둔다.

1. **자주 빠지는 함정**: 가짜 CSS 반복 그라디언트 노이즈 금지(`128 / devicePixelRatio` Canvas 필수), 보색 혼합 금지, 중앙 방사형 마스크 필수, 고정 시간 전환 대신 스프링 적분 필수.
2. **복사 가능한 위임 프롬프트 템플릿**: `[ ]` 자리표시자(주제, 카드 수, 표제 목록)와 원클릭 복사 버튼.
3. **핵심 구현 스크립트 블록**: Canvas 그레인 생성기, 5겹 레이어+마스크 CSS, 스프링 호버 스크립트.

## 적용 및 검증 절차

1. `references/grain-gradient-card-wall.html`에서 마크업, 팔레트 토큰(`--c1-top` 등), Canvas 그레인, SVG 빌더, 스프링 스크립트, 하단 `.code-ledger`를 가져온다.
2. 대상 레이아웃(3x2 월, 2열 배너, 단일 히어로)에 맞춰 카드 수, 표제, `aria-label`, SVG `<title>`/`<desc>`를 작성한다.
3. Playwright(`devicePixelRatio = 2`)로 `--card-grain-tile-size`가 `64.000px`인지, 호버 시 `--blob-x`/`--pat-x` 역패럴랙스가 동작하는지, `overflowX`가 0인지 확인한다.

