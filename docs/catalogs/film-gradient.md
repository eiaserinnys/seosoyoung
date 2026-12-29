---
axis:
- color.palette
applies_to:
  media:
  - still
  - video
  - html
  operations:
  - plan
  - generate
  - edit
  - style
sample_cues:
- 'Tokyo Midnight (#F4E6D2, #E59654, #1F6E6A, #0A1114)'
- 'Hong Kong 1962 WONG KAR-WAI TUNGSTEN (#F7DFC2, #B23532, #265952, #120A0A)'
- 'Silver Gelatin 흑백 필름 (#F4F3EE, #BAB8B1, #545558, #0D0E10)'
- 영화 필름 그라데이션, 메시 그라데이션 배경, 히어로 배너
- 틸 앤 오렌지, 황혼 보랏빛, 새벽 안개, 사막 금빛, 심해 남색
title: film-gradient
description: '영화 필름 색감의 4색 그라데이션 10선(@guanmo_ai)과 HEX 코드, 색마다의 자리(위쪽 빛, 왼쪽 번짐, 오른쪽
  번짐, 아래 그림자), HTML 배경용 CSS 재현식을 제공하는 배색 카탈로그. 시네마틱한 배경 그라데이션, 표지와 히어로 배너, 썸네일, 이미지
  생성 프롬프트의 영화 같은 색보정을 정할 때 사용한다.

  '
tags:
- catalog-entry
- film-gradient
- catalog-body
source_path: catalogs/film-gradient
id: pub_2d03dde36f1b
category: catalog
subcategory: common
updated_at: '2026-12-29T04:59:57.010Z'
---

# film-gradient

영화 필름 색감의 4색 그라데이션 10선(@guanmo_ai 「电影胶片级渐变」)에서 장면 분위기에 맞는 것을 골라, 네 색의 HEX와 자리(위쪽 빛, 왼쪽 번짐, 오른쪽 번짐, 아래 그림자)를 이미지 생성 프롬프트의 색보정이나 HTML 배경 그라데이션에 적는다.

## 쓰는 곳과 쓰지 않는 곳

- 쓴다: 영화 스틸 같은 색감이 필요한 이미지 생성 프롬프트(`gpt-image-gen`, 미드저니, 아티클 커버, 썸네일)의 색보정. 발행 페이지의 표지, 히어로 배너, 섹션 무대, 슬라이드와 영상 배경처럼 글자를 얹을 부드러운 메시 그라데이션 바탕. `grain-gradient-card`의 여섯 팔레트 밖 새 배색.
- 쓰지 않는다: 디자인 토큰이 있는 화면(`ui-design.md` 토큰 우선). HTML 페이지의 바탕, 글자, 표, 버튼은 프리셋 토큰을 쓰고, 이 카탈로그는 프리셋이 색을 정하지 않는 그림과 시각 무대에만 쓴다(`html-make` 「그림의 배색과 조명」). 정본 화풍이 색을 정한 스킬(`generate-chibi-seosoyoung`, `psychedelic-maid`)에도 쓰지 않는다.
- 다섯 색이 필요한 배색, 밝고 화사한 팝 배색은 `color-palette`(5색 100선)에서 고른다.
- 이미 찍은 사진의 RAW 현상과 색보정은 `raw-color-grading` 스킬로 한다. 이 카탈로그의 색을 사진 전체에 입히면 흰색까지 물든다.

## 열 가지 그라데이션

| 번호 | 이름 (원문) | 필름과 장면 (원문 태그) | 01 빛 | 02 왼쪽 | 03 오른쪽 | 04 그림자 |
|---|---|---|---|---|---|---|
| 01 | Tokyo Midnight (도쿄의 한밤) | 35MM CINEMA, RAINY NEON, KODAK 500T | `#F4E6D2` | `#E59654` | `#1F6E6A` | `#0A1114` |
| 02 | California Haze (캘리포니아의 연무) | 35MM CINEMA, GOLDEN HOUR, PORTRA 400 | `#FCE3C4` | `#E08266` | `#6A587B` | `#181722` |
| 03 | Hong Kong 1962 (홍콩 1962) | 35MM CINEMA, WONG KAR-WAI, TUNGSTEN | `#F7DFC2` | `#B23532` | `#265952` | `#120A0A` |
| 04 | Parisian Dawn (파리의 새벽) | 35MM CINEMA, NOUVELLE VAGUE, MORNING | `#F8F2EC` | `#D6A4A8` | `#5E758E` | `#171C24` |
| 05 | Arrakis Gold (아라키스의 금빛) | 65MM CINEMA, DESERT IMAX, SOLAR DUST | `#FAF0DC` | `#E2AF6F` | `#9E5B34` | `#1A130F` |
| 06 | Seoul Afterglow (서울의 잔광) | 35MM CINEMA, MIDNIGHT RAIN, ANAMORPHIC | `#F2EDF6` | `#D47B9E` | `#3A589C` | `#0C1020` |
| 07 | Nordic Winter (북유럽의 겨울) | 35MM CINEMA, WINTER SILENCE, 5600K | `#EFF4F6` | `#9CB8C6` | `#335B5E` | `#0D171C` |
| 08 | Roman Afternoon (로마의 오후) | 35MM CINEMA, ITALIAN SUMMER, KODACHROME | `#FAF1E1` | `#D97B54` | `#5E6B47` | `#1C1612` |
| 09 | Ocean Solitude (바다의 고독) | 35MM CINEMA, COASTAL DRAMA, DEEP BLUE | `#EAF3F5` | `#78B0BE` | `#244A73` | `#07111F` |
| 10 | Silver Gelatin (젤라틴 실버) | 35MM MONO, DOUBLE-X 5222, SILVER | `#F4F3EE` | `#BAB8B1` | `#545558` | `#0D0E10` |

| 번호 | 원문 설명 | 우리말 | 색의 성격 |
|---|---|---|---|
| 01 | Sodium streetlamp warmth diffused in wet emerald rain. | 나트륨 가로등의 온기가 젖은 에메랄드빛 비에 번진다. | 주황 가로등빛과 청록 비가 맞서는 틸 앤 오렌지. 비 오는 밤거리, 네온 |
| 02 | Sun-bleached coast dissolving into twilight violet. | 햇볕에 바랜 해안이 황혼의 보랏빛으로 녹아든다. | 살구빛 햇살과 황혼의 보라. 골든 아워, 노을 진 바닷가 |
| 03 | Hallway amber bleeding into crimson and jade shadow. | 복도의 호박색 불빛이 진홍과 비취색 그림자로 번진다. | 텅스텐 실내등, 진홍, 비취. 왕가위풍 홍콩 영화 |
| 04 | Pale limestone mist warmed by muted rose skylight. | 옅은 석회암빛 안개를 차분한 장밋빛 하늘이 데운다. | 밝은 안개에 장밋빛과 회청색. 새벽, 누벨바그, 조용한 아침 |
| 05 | Sun-scorched ivory sinking into bronze desert ochre. | 볕에 그을린 상아색이 청동빛 사막 황토로 가라앉는다. | 상아색, 금빛 모래, 청동. 사막 행성 서사극, 태양 먼지 |
| 06 | Frosted street haze reflecting rose neon and cobalt. | 서리 낀 거리의 안개에 장밋빛 네온과 코발트가 비친다. | 연보라 안개, 분홍 네온, 코발트. 비 오는 한밤 도시 |
| 07 | Overcast snow glare drifting over slate and pine. | 흐린 날 눈빛 반사가 점판암과 소나무 위로 흐른다. | 눈빛, 회청색, 소나무빛 청록. 흐린 겨울, 고요 |
| 08 | Warm travertine light meeting terracotta and olive. | 따뜻한 트래버틴 빛이 테라코타와 올리브를 만난다. | 크림색 석재, 테라코타, 올리브. 이탈리아 여름 오후 |
| 09 | Moonlit sea fog descending into Prussian depth. | 달빛 어린 바다 안개가 프러시안 블루의 깊이로 내려앉는다. | 바다 안개, 물색, 심해 남색. 해안 드라마, 달밤 |
| 10 | Luminous silver-halide highlight dissolving into noir. | 빛나는 은염 하이라이트가 누아르로 녹아든다. | 은빛에서 검정까지 무채색 계조. 흑백 필름, 누아르 |

## 상황별 빠른 선택

- 따뜻한 빛과 차가운 그림자가 맞서는 틸 앤 오렌지 계열: 01, 03, 08.
- 황혼과 밤의 보랏빛, 분홍 네온: 02, 06.
- 새벽과 흐린 날의 옅은 빛: 04, 07.
- 한 계열로 이어지는 계조: 05 금빛과 청동, 09 물색과 심해 남색, 10 흑백.

## 네 색의 자리

원본 열 장은 짜임이 같다. 위쪽 3분의 1은 01이 차지하고, 화면 높이 40~45% 근처에서 02가 왼쪽 가장자리, 03이 오른쪽 가장자리에서 번져 들어와 가운데서 만나며, 아래 3분의 1은 04로 가라앉는다. 경계는 모두 넓게 흐려 선이 보이지 않는다.

| 색 | 자리 | 쓰임 |
|---|---|---|
| 01 | 위쪽 바탕, 빛 | 하이라이트, 하늘, 어두운 바탕 위 글자 |
| 02 | 왼쪽에서 번지는 색 | 주 색감. 대개 따뜻한 쪽(주황, 산호, 진홍, 장밋빛, 금빛, 테라코타) |
| 03 | 오른쪽에서 번지는 색 | 맞서는 색감. 대개 차갑거나 깊은 쪽(청록, 보라, 비취, 회청, 코발트, 올리브) |
| 04 | 아래 바탕, 가장 짙은 그림자 | 글자를 얹는 판, 윤곽 |

05, 07, 09, 10은 02와 03이 같은 계열이라 따뜻함과 차가움의 대비 대신 밝기 계조로 깊이를 만든다.

글자 대비:
- 04 위 01 글자: 열 가지 모두 14:1 이상이다. 원본 시트도 아래 04 영역에 01 계열 글자를 얹는다.
- 03 위 01 글자: 4.3:1~8.1:1이다. 04 Parisian Dawn(4.3:1)만 본문 글자 기준 4.5:1에 못 미치므로 큰 제목에만 쓴다.
- 02 위 글자: 01 글자는 03 Hong Kong 1962(4.7:1)를 빼면 3:1에 못 미치므로 04 글자를 쓴다. 03 Hong Kong 1962의 진홍 위 04 글자는 3.2:1이라 큰 제목에만 쓴다.

## 적는 법

이름은 원작자가 붙인 창작명이라 모델이 아는 프리셋이 아니다. 이름과 함께 네 HEX와 자리를 적는다. 영어 프롬프트에는 원문 이름과 장면 태그를 그대로 쓴다.

이미지 생성 프롬프트 예(01 Tokyo Midnight):

```text
Color grade "Tokyo Midnight" (35mm film still, Kodak 500T, rainy neon night): highlights and upper sky #F4E6D2, warm glow bleeding in from the left #E59654, cool shadow tone from the right #1F6E6A, deepest blacks #0A1114. Soft cinematic gradient falloff between the four colors; keep every element within this palette.
```

- 생성 이미지에서 HEX가 정확히 재현되지는 않는다. 정확한 색이 필요한 바탕과 글자는 생성 뒤 HTML이나 CSS로 얹는다.
- 빛의 방향과 배치는 `lighting-setup` 카탈로그의 용어로 함께 적는다.

HTML 배경 그라데이션은 네 색을 사용자 정의 속성으로 두고 아래 세 겹을 쓴다. 원본 열 장에 맞춰 위치와 폭을 정했고, 경계가 보이지 않도록 투명도를 다섯 단계로 부드럽게 줄인다. `color-mix()`를 쓰므로 Chrome 111, Safari 16.2, Firefox 113 이후 브라우저에서 그려진다.

```css
.film-gradient {
  --fg-1: #F4E6D2; /* 01 빛 */
  --fg-2: #E59654; /* 02 왼쪽 */
  --fg-3: #1F6E6A; /* 03 오른쪽 */
  --fg-4: #0A1114; /* 04 그림자 */
  background:
    radial-gradient(78% 40% at -5% 41%,
      var(--fg-2) 0%,
      color-mix(in srgb, var(--fg-2) 84%, transparent) 25%,
      color-mix(in srgb, var(--fg-2) 50%, transparent) 50%,
      color-mix(in srgb, var(--fg-2) 16%, transparent) 75%,
      transparent 100%),
    radial-gradient(105% 40% at 105% 46%,
      var(--fg-3) 0%,
      color-mix(in srgb, var(--fg-3) 84%, transparent) 25%,
      color-mix(in srgb, var(--fg-3) 50%, transparent) 50%,
      color-mix(in srgb, var(--fg-3) 16%, transparent) 75%,
      transparent 100%),
    linear-gradient(to bottom,
      var(--fg-1) 30%,
      color-mix(in srgb, var(--fg-4) 16%, var(--fg-1)) 36%,
      color-mix(in srgb, var(--fg-4) 50%, var(--fg-1)) 42%,
      color-mix(in srgb, var(--fg-4) 84%, var(--fg-1)) 49%,
      var(--fg-4) 55%);
}
```

- 다른 그라데이션은 네 속성 값만 표의 HEX로 바꾼다.
- 08 Roman Afternoon은 원본의 밝은 부분이 더 길게 내려오므로 맨 아래 겹의 위치를 30, 36, 42, 49, 55%에서 40, 48, 55, 63, 70%로 내린다.
- 필름 질감은 `grain-gradient-card`의 Canvas 그레인을 위에 얹어 더한다.

## 원본 시트의 짜임

900x1200 세로 카드 열 장이다. 위 왼쪽에 필름 형식(35MM CINEMA, 05는 65MM CINEMA, 10은 35MM MONO), 위 오른쪽에 「FILM STILL 01/10」 순번을 둔다. 아래 왼쪽에 장면 태그 한 줄, 두 줄 제목(세리프, 둘째 줄 기울임), 한 줄 설명을 두고, 아래 오른쪽에 둥근 칸 넷에 색 견본과 HEX를 둔다. 글자는 모두 04 바탕 위 01 계열 색이다. 표지와 썸네일에서 이 짜임을 빌릴 수 있다.

## 원본 자료

- 출처: @guanmo_ai(观默)의 X 게시물 https://x.com/guanmo_ai/status/2132777694077010273 . 본문은 「直接抄作业，10 组顶尖电影胶片级渐变」(그대로 베껴 쓰라, 최상급 영화 필름 그라데이션 10조) 한 줄이고 배색은 첨부 이미지 10장에만 있다.
- 라이선스: 게시물과 이미지에 라이선스나 사용 조건 표기가 없다. 작성자가 가져다 쓰라고 공개한 배색이므로 HEX와 배치는 작업에 쓰되, 원본 이미지는 발행물에 다시 싣지 않고 배색을 소개할 때는 출처(@guanmo_ai)를 밝힌다.
- 이름, 장면 태그, 영어 설명은 시트 글을 그대로 옮겼다. 우리말 이름과 번역, 색의 성격, CSS 재현식은 이 카탈로그에서 붙였다.
- HEX는 시트 글자를 읽은 뒤 색 견본 픽셀과 대조했다. 40색 모두 채널마다 2 이내로 맞는다(JPEG 압축 오차).
- CSS 재현식을 크로미움으로 그려 원본과 비교한 평균 색 차이는 0~255 가운데 약 14다(08은 위 조정을 넣은 값).
- 게시물에 올린 순서는 시트 순번과 다르다. 게시물 1~10번째 이미지가 시트 04, 07, 01, 02, 03, 05, 09, 10, 08, 06이다.
- 원본 이미지(시트 순번):
  - 01 https://pbs.twimg.com/media/HZRxVbjbAAA9rDo.jpg?name=orig
  - 02 https://pbs.twimg.com/media/HZRxVbpa0AASObk.jpg?name=orig
  - 03 https://pbs.twimg.com/media/HZRxVbnaYAAnduZ.jpg?name=orig
  - 04 https://pbs.twimg.com/media/HZRxVbjaIAAGx7_.jpg?name=orig
  - 05 https://pbs.twimg.com/media/HZRxVblbMAAGBVL.jpg?name=orig
  - 06 https://pbs.twimg.com/media/HZRxVbsbgAAoKsT.jpg?name=orig
  - 07 https://pbs.twimg.com/media/HZRxVbkawAAT1LH.jpg?name=orig
  - 08 https://pbs.twimg.com/media/HZRxVbvbwAAumzc.jpg?name=orig
  - 09 https://pbs.twimg.com/media/HZRxVboaYAA4Oow.jpg?name=orig
  - 10 https://pbs.twimg.com/media/HZRxVbzbMAAwhEK.jpg?name=orig

