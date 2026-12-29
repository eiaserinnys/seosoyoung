---
title: CATALOG.md
description: ''
tags:
- skill-body
- seosoyoung-canon
source_path: catalogs/seosoyoung-canon/CATALOG.md
id: pub_db98553b873b
category: catalog
subcategory: common
updated_at: '2026-11-30T05:37:13.985Z'
---

# seosoyoung-canon (서소영 캐릭터 정본 시드 및 화풍별 시트 오버레이)

서소영을 그리는 이미지와 영상 생성에서 화풍별 정본 시드(일러스트, 실사, 선화, PAS, 치비 라인아트)와 바뀌지 않는 외형, 시드 충돌 해결 규칙, 그리고 범용 표정(`character-acting`)과 조명(`lighting-setup`)을 서소영 화풍에 맞게 인스턴스화한 12칸 레퍼런스 시트 좌표를 정의한다. 파일은 공통 리포 `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/`에 있다.

## 1. 다른 카탈로그와의 직교 조합 관계

- **인물 정체성과 화풍(`axis: subject.identity`, `composition: bundle`)**: 이 카탈로그가 정한다. 한 장면에서는 다섯 화풍(`illustration`, `realistic`, `lineart`, `pas`, `chibi-lineart`) 가운데 하나만 고른다.
- **표정과 고개 각도(`axis: subject.expression`, `subject.head-angle`)**: 범용 정의와 AU 코드는 `character-acting`이 정본이다. 서소영을 그릴 때는 아래 4절의 화풍별 12칸 오버레이 시트(`{style}-facs-12.png`, `{style}-angles-12.png`)를 보조 입력 이미지로 결합한다.
- **카메라 구도와 렌즈(`axis: camera.shot-size`, `camera.angle`, `camera.lens`)**: `camera-framing`이 정본이다.
- **조명과 배색(`axis: light.setup`, `color.palette`)**: `lighting-setup`과 `color-palette`가 정본이다. 서소영 화풍별 조명 음영 시트는 아래 4절의 `{style}-lighting-12.png` 오버레이를 쓴다.

## 2. 화풍별 정본 시드 (5대 화풍)

네 가지 일반 화풍(`illustration`, `realistic`, `lineart`, `pas`)은 `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/canonical/{화풍 폴더}/{종류}.png`에 있고, 치비 라인아트(`chibi-lineart`)는 `$AGENT_COMMON_FILES_DIR/skills/generate-chibi-seosoyoung/`에 있다.

| 화풍 ID | 경로 / 폴더 | 그림의 특징 | 맞는 결과물 |
|---|---|---|---|
| `illustration` | `canonical/illustration/` | 수채화 같은 붓질의 회화풍 애니메이션 일러스트. 가는 머리 결, 채도 낮은 색, 옅은 종이 결 | 기본값. 일러스트 톤 카드, 동양풍 에디토리얼 |
| `realistic` | `canonical/realistic/` | 실제 인물 사진. 밝은 회색 스튜디오 배경, 부드러운 확산광 | 도서관 컷, 시네마틱 포트레이트, 사진 톤 카드 |
| `lineart` | `canonical/lineart/` | 균일한 가는 검은 외곽선과 그라데이션 없는 평면 채색 | 다른 화풍으로 다시 바꿀 때의 간결한 베이스, 웹툰과 도식 톤, 패션 스케치 포스터 |
| `pas` | `canonical/pas/` | 밝고 깨끗한 애니메이션 캐릭터 일러스트. 가는 갈색 선, 부드러운 셀 음영, 은하처럼 빛나는 여러 색 눈동자, 윤기 있는 짙은 갈색 머리 | PAS 화면과 같은 톤, 밝은 캐릭터 카드, 버튜버와 굿즈 톤 |
| `chibi-lineart` | `generate-chibi-seosoyoung/assets/style-reference.png` + `data/style.json` | 가는 검은 펜선의 귀여운 치비 라인아트, 순백 배경, 흰 한복과 하늘색 단일 포인트 | 블로그, 다이제스트, 인사이트 아티클 섹션 삽화 (배색 100선과 조명 25선을 더하지 않음) |

| 종류 | 파일 (`canonical/{style}/`) | `gallery-post` inputs의 같은 파일 (일러스트 / 실사 / 선화) |
|---|---|---|
| 한복 프로필 | `hanbok-profile.png` | `서소영 (포트레이트).png` / `서소영 (실사, 포트레이트).png` / `서소영 (선화 프로필).png` |
| 한복 3면도 | `hanbok-three-view.png` | `서소영.png` / `서소영 (실사).png` / `서소영 (선화 3면도).png` |
| 일상복 프로필 | `casual-profile.png` | `서소영 (캐시미어 포트레이트).png` / `서소영 (실사, 캐시미어 포트레이트).png` / `서소영 (선화 캐시미어 포트레이트).png` |
| 일상복 3면도 | `casual-three-view.png` | `서소영 (일상복 3면도).png` / `서소영 (실사, 일상복 3면도).png` / `서소영 (선화 일상복 3면도).png` |

- 같은 칸의 두 파일은 바이트까지 같다. 크기, sha256, 갤러리 R2 원본 주소는 `references/manifest.json`에 있다.
- `pas` 화풍에는 `casual-full-body.png`(전신 원화) 한 장을 더 둔다.
- `realistic` 화풍의 **실사 얼굴 정본은 정면 2종과 그 낙서 판**이다(261130 디렉터 결정, 카드 #2009). 한복 프로필(Image 1)과 실사 고개 각도 시트(Image 2)를 넣어 Nano Banana Pro 2k로 만들었고, 여덟 모델 가운데 디렉터가 골랐다. 한복 원본 얼굴 그대로이고 고개가 수평이며, 눈 옆 잔머리에 격자 모아레가 없다. #2007의 Seedream 5.5 판은 얼굴이 중국풍으로 바뀌어 바꿨다(옛 판은 공통 리포 이력에 있다). 실사 서소영의 얼굴 시드와 영상 얼굴 레퍼런스는 이 판을 먼저 쓴다. 옛 `pas-casual-profile.png`, `modern-casual-profile.png`는 남겨 두되 얼굴 시드로 쓰지 않는다.
  - **자연화 조합 A와 미세 비대칭 (261130 디렉터 결정, 카드 #2021)**: 같은 날 AI 미인 티를 덜어 낸 판으로 정면을 두 번 바꿨다. 먼저 Nano Banana Pro에 그때의 정면을 원본으로 넣어 구도, 머리, 옷은 그대로 두고 부위마다 다른 피부 결, 옅은 일상 화장, 덜 뾰족한 턱만 고쳤다(조합 A). 이어서 조합 A 정면의 화면 오른쪽 입꼬리, 화면 왼쪽 눈썹, 화면 오른쪽 눈의 뜬 정도를 아주 조금 다르게 한 미세 비대칭 판(a2)을 지금 정본으로 골랐다. 모던과 메이드 정면은 조합 A 판을 원본으로, 새 PAS 정면을 Image 2로 넣어 얼굴만 맞췄고, 낙서 판과 아래 표정, 고개 각도 시트도 새 정면으로 다시 만들었다. 2D 정본에서 새 얼굴을 만드는 안과 개성파 배우, 아이돌의 특징을 말로 풀어 섞는 안도 시험했으나 고르지 않았다(작업 폴더 `.local/artifacts/c2021-face-natural`, 옛 판은 공통 리포 이력). 얼굴을 더 고칠 때도 지금 정면을 원본으로 넣고 고칠 자리만 적는다. Nano Banana Pro는 홍채 크기를 줄이라는 지시를 듣지 않고, 피부 결을 살리면 옅은 주근깨와 붉은 코끝이 따라 나온다. 이미 고친 정면을 다시 고치면 지시와 상관없이 눈매가 조금 길어지고 피부가 조금 매끈해진다. 비대칭은 「very slightly」가 무표정을 지키는 상한이고, 「slightly」부터는 미소가 된다. 메이드 정면을 맞출 때는 Image 2의 머리끈과 토끼 핀이 따라 들어오거나 렌즈 무늬가 사라질 수 있어, Image 2에서는 얼굴 모양, 피부, 화장, 비대칭만 가져오고 렌즈와 풀어 내린 머리는 Image 1대로 둔다고 적는다.
  - `pas-casual-front.png`(2048x2048): PAS 의상 정면. 짙은 갈색 양갈래, 파란 유리구슬 머리끈, 파란 토끼 머리핀, 금색 네잎클로버 목걸이, 크림 꽈배기 니트.
  - `modern-casual-front.png`(2048x2048): 머리를 푼 모던 일상복 정면. PAS 정면과 같은 입력(한복 프로필, 고개 각도 시트)에서 머리와 옷만 글로 바꿔 만들었다. 머리끈 없이 귀 뒤로 넘겨 짙은 보라 구슬 귀걸이가 보이고, 차콜 V넥 니트 위에 캐멀 롱코트. 얼굴 정본을 새 모습으로 넓힐 때는 정면 정본이나 한복 프로필을 얼굴 입력으로 넣고 머리와 옷만 바꾸게 한다. Seedream은 얼굴을 다른 사람처럼 바꾸고, gpt-image 계열은 머리에 격자 모아레를 남기니 쓰지 않는다(#2007, #2009).
  - `pas-casual-front-doodle-heavy.png`, `modern-casual-front-doodle-heavy.png`: 진한 마커 낙서 판(안경 테두리, 콧수염, 고양이 수염, 이마 별, 볼 소용돌이). Seedance 2.5의 실사 인물 필터를 지나려고 Seedance 2.5에만 쓴다. MAGI-2를 비롯한 다른 모델에는 낙서 없는 정면을 넣는다(261130 디렉터 지시).
  - `psychedelic-maid-front.png`(2048x2048): 사이키델릭 메이드 차림의 실사 정면(261130 디렉터 지시, 카드 #2009). PAS 정면의 얼굴에 `psychedelic-maid` 캐릭터 시트의 의상과 곱슬머리를 입혔다. 카드 #2021에서 자연화 조합 A와 미세 비대칭 얼굴로 다시 맞췄다. 눈은 뱅글뱅글 도는 동심원이 아니라 눈 정본 색의 동심원 무늬 컬러 렌즈를 낀 정도로 둔다. 실사 메이드 장면의 얼굴과 상반신 시드로 쓴다.
  - `psychedelic-maid-three-view.png`(2048x1360): 사이키델릭 메이드 전신 앞, 옆, 뒤 3면도(261130 디렉터 지시, 카드 #2009). PAS 3면도의 배치, 메이드 정면, 메이드 캐릭터 시트를 넣어 GPT Image 2.6 Flare(quality high)로 만들었다. 부푼 소매, 프릴 소맷부리, 속치마 프릴, 검정과 흰색 가로 줄무늬 니삭스, 버클 메리제인, 뒤의 큰 앞치마 리본까지 캐릭터 시트를 따른다. Nano Banana Pro 판은 소매가 밋밋해 고르지 않았다. 실사 메이드의 전신 의상 레퍼런스로 쓴다.
- `realistic` 화풍에는 Foyege 4차원 피부 질감 공식(`seedance-skin-texture`)을 적용한 **실사 PAS 의상 레퍼런스 4종**을 함께 둔다 (`canonical/realistic/`). 얼굴은 옛 판이라 의상 참고로 쓴다:
  - `pas-casual-profile.png`: Foyege 4차원 정적 피부 공식(자연 반무광, 6개 안면 구역별 질감, 절제된 결점, 국소 하이라이트 분포)을 적용한 실사 서소영 PAS 의상 클로즈업 프로필(크림 꽈배기 니트, 파란 유리구슬 머리끈, 파란 토끼 머리핀, 금색 네잎클로버 목걸이).
  - `pas-casual-profile-doodle-heavy.png`: Seedance 2.5 실사 인물 필터 통과용 진한 마커 낙서 판(안경 테두리, 콧수염, 고양이 수염, 이마 별, 볼 소용돌이). `@Image1` 얼굴 및 상반신 의상 레퍼런스로 넣는다.
  - `pas-casual-three-view.png`: 같은 피부 톤과 다크 브라운 머리색, 원단별 반사 대비를 적용한 실사 서소영 PAS 의상 전신 3면도.
  - `pas-casual-three-view-faceless.png`: 앞모습과 옆모습 얼굴을 회색 타원으로 마스킹한 Seedance `@Image2` 전신 의상 참조용 3면도.
- `realistic` 화풍의 **모던 일상복 2종**은 실사 일상복의 기본값이다(261124 디렉터 결정, 카드 #1835). 일상, 도시, 사진 톤 카드처럼 현대 장면의 실사 서소영은 이 두 장을 시드로 쓴다. 실사 회색 캐시미어 일상복(`casual-*`)은 갤러리 입력과 바이트를 맞춘 옛 정본이라 남겨 두되, 새 실사 일상 장면의 시드로 쓰지 않는다.
  - `modern-casual-profile.png`: 같은 얼굴에 머리를 푼 클로즈업 프로필(1024x1024). 차콜 V넥 캐시미어 니트 위에 캐멀 롱코트, Foyege 4차원 정적 피부 공식.
  - `modern-casual-three-view.png`: 앞, 오른쪽 옆, 뒤 전신 3면도(1536x1024). 캐멀 싱글 롱코트, 차콜 V넥 니트, 차콜 H라인 롱스커트, 비치는 검정 타이츠, 4cm 블록힐 검정 슬링백, 검정 가죽 토트백.
- `realistic` 화풍의 **표정과 고개 각도 시트는 얼굴 정본마다 한 벌씩** 있다(261130 디렉터 지시, 카드 #2009). 4절의 한복 시트를 Image 1(격자, 캡션, 칸마다의 표정과 각도)로, 정면 정본을 Image 2(얼굴, 머리, 옷)로 넣어 2k 4:3으로 다시 만들었다. 카드 #2021에서 미세 비대칭까지 더한 정면으로 같은 모델과 프롬프트에 「Image 2의 실제 피부 결과 옅은 화장」, 「Image 2와 같은 좌우의 미세한 비대칭」 두 줄만 더해 여섯 장을 다시 만들었다. 표정 시트는 GPT Image 2.6 Flare(quality high, 2336x1744)이고, 고개 각도 시트는 PAS와 모던이 Nano Banana Pro(2400x1792), 메이드가 GPT Image 2.6 Flare(2336x1744)다. 메이드 고개 각도는 Nano Banana Pro가 두 번 다 몇 칸(반측면 고개 들기, 고개 들기, 고개 갸웃하기)을 정면으로 그려 GPT Image 판을 골랐다. 표정 시트도 처음에는 Nano Banana Pro로 만들었으나 GPT Image 쪽 표정이 더 예쁘다는 디렉터 판단으로 바꿨다(261130). 다시 만들 때도 표정 시트는 GPT Image Flare 계열로 만든다. 칸 배치와 캡션은 한복 시트와 같아 4절의 칸 좌표표를 그대로 쓴다.
  - PAS 의상: `facs/realistic-pas-facs-12.png`, `angles/realistic-pas-angles-12.png`
  - 모던 일상복: `facs/realistic-modern-facs-12.png`, `angles/realistic-modern-angles-12.png`
  - 사이키델릭 메이드: `facs/realistic-maid-facs-12.png`, `angles/realistic-maid-angles-12.png`(261130 디렉터 지시, 카드 #2009). 메이드 정면을 Image 2로 넣었고, 동심원 컬러 렌즈가 눈을 뜬 칸에 보인다.
  - 영상(MAGI-2)에서 표정과 고개를 지시할 때 그 클립의 얼굴 정본에 맞는 두 장을 함께 넣고 비트마다 칸 캡션으로 가리킨다(숏츠는 `seosoyoung-shorts` 2절 「표정」). 레퍼런스가 없으면 MAGI-2가 제멋대로 연기해 예쁘지 않다(디렉터). 낙서 없는 실사 얼굴이 들어 있어 Seedance 2.5에는 넣지 않는다.
  - Seedream 5.5로 정면에서 표정만 바꾼 낱장 16장은 예쁘지 않아 폐기했다. 같은 방식으로 다시 만들지 않는다.

## 3. 바뀌지 않는 외형과 시드 우선 충돌 해결 규칙

### 바뀌지 않는 외형
- 가운데 가르마의 긴 검은 머리를 귀 높이에서 낮은 양갈래로 묶는다. 묶은 자리에 크고 짙은 유리구슬 머리끈을 달고, 짙은 구슬을 늘어뜨린 귀걸이를 한다.
- **실사 모던 일상복(`realistic`의 `modern-casual-*`) 예외 머리**: 양갈래를 풀어 내린다. 가운데 가르마는 그대로이고, 허리 중간까지 오는 긴 레이어드 컷에 턱선부터 얼굴 옆 레이어, 끝은 C컬과 느슨한 웨이브다. 한쪽을 귀 뒤로 넘겨 귀걸이가 보이게 하고 머리끈은 달지 않는다. 짙은 구슬 귀걸이는 그대로다.
- **한복**: 짙은 무늬가 비치는 검은 겹 한복, 보라색 안 자락, 회색 무늬 깃. 선화 정본의 깃은 흰색이며 치비 라인아트는 흰 한복에 하늘색 깃과 허리끈이다.
- **일상복(`illustration`, `lineart`, 실사 옛 정본 `realistic/casual-*`)**: 회색 캐시미어 스웨터, 검정 플레어 스커트, 검정 단색 오버니삭스, 검정 메리제인.
- **실사 모던 일상복(`realistic` 기본)**: 캐멀 싱글 롱코트, 차콜 V넥 캐시미어 니트, 차콜 H라인 롱스커트, 비치는 검정 타이츠, 4cm 블록힐 검정 슬링백, 검정 가죽 토트백. 2026 가을 겨울 한국의 엘레강트 미니멀(그라운 우먼) 갈래다.
- **PAS 화풍(`pas`) 예외 외형**: 짙은 갈색 머리에 파란 유리구슬 머리끈, 왼쪽에 작은 파란 토끼 머리핀, 은하처럼 빛나는 파랑 보라 눈동자, 귀걸이 대신 가는 금색 클로버 목걸이. 일상복은 크림색 꽈배기 니트 스웨터, 파란 체크 주름 미니스커트, 검정 오버니삭스, 짙은 갈색 로퍼, 파란 인형 고리를 단 검은 어깨 가방이다.

### 시드 고르는 순서와 충돌 해결 (`gallery-post`, `gpt-image-gen`, `x-image-post` 공통)
1. 결과물의 화풍을 먼저 고른다(미지정 시 `illustration`).
2. 얼굴과 상반신이 중심이면 프로필(`*-profile.png`), 전신이나 옆모습과 뒷모습이 필요하면 3면도(`*-three-view.png`)를 첫 입력 이미지(`--input-image`)로 넣는다. 실사 화풍의 얼굴과 상반신은 정면 정본(`pas-casual-front.png`, `modern-casual-front.png`)을 넣고, 실사 일상 장면은 모던 일상복(`modern-casual-*`)을 쓴다.
3. **헤어스타일 지정 충돌 처리**: 서소영을 시드로 사용하는 순간 헤어스타일은 시드 이미지의 것을 정본으로 따른다. 외부 프롬프트에 다른 머리 모양(`short bob`, `long blonde hair`, `twin braids`, `high ponytail` 등)이 있으면 제거하거나 `keep her canonical low twin-tails from Image 1`로 일반화한다(실사 모던 일상복 시드면 `keep her canonical loose long hair from Image 1`). 모자나 후드처럼 머리를 가리는 소품 지시는 유지해도 무방하다.
4. **배색과 의상 색 충돌 처리**: `color-palette`를 함께 쓸 때 인물의 머리, 피부, 정본 의상 색은 시드에 맡기고 팔레트 HEX는 배경, 소품, 전체 조명 색조에만 적용한다.

## 4. 화풍별 12칸 레퍼런스 시트 오버레이 (`bindings`)

`illustration`, `realistic`, `lineart`, `pas` 네 화풍은 범용 카탈로그(`character-acting`, `lighting-setup`)의 항목을 서소영 시드에 직접 렌더링한 4열 3행(2048x1536) 레퍼런스 시트를 가진다. 실사는 2절의 PAS 의상판과 모던판(표정 2336x1744, 고개 각도 2400x1792)이 더 있다. 치비 라인아트(`chibi-lineart`)에는 아래 시트 이미지를 넣지 않고 텍스트 프롬프트(`cues`)만 쓴다.

칸 좌표표는 이 카드의 하위 카드 세 장(표정, 고개 각도, 라이팅)에 있다. 세 시트 모두 4열 3행이고, 칸 좌표는 `#r{행}c{열}`, 칸 번호는 왼쪽 위부터 가로 순서다. 시트를 입력 이미지로 넣을 때만 그 시트의 하위 카드를 읽어 칸과 연결 항목, 시트 캡션을 확인한다.

## 5. 다중 레퍼런스 시트 조합 프롬프트 예시

```text
Image 1 is the identity and art-style reference of the character Seo Soyoung. Image 2 is her FACS expression sheet; use only the facial expression of the cell captioned "AU6+12 Duchenne Smile" (Row 1, Column 3: genuine smile, raised cheeks, crescent eyes). Image 3 is a line-art camera composition guide; copy only its camera angle, framing and figure placement (Low Angle Shot: camera near the ground looking up at her standing tall). Do not copy image 3's line-art style, setting or other details, and ignore all captions and text in images 2 and 3.
Scene: ...
Render in exactly the art style of image 1. Same face, hair, hair ornaments, earrings and outfit as image 1. No text.
```

## 6. 원본과 경로
- 로컬: `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/` (`canonical/`, `facs/`, `angles/`, `lighting/`, `manifest.json`), 정본 갤러리 스크립트는 `scripts/gallery_page.py`
- R2 보관본: 로컬 `references/`와 같은 상대 경로로 `https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seosoyoung-canon/` 아래에 있다 (`canonical/{화풍}/{종류}.png`, `facs/{style}-facs-12.png`, `angles/{style}-angles-12.png`, `lighting/{style}-lighting-12.png`). 치비 화풍 참조는 https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/generate-chibi-seosoyoung/style-reference.png
- 한눈에 보는 페이지: 서재 정본 갤러리 https://seosoyoung.eiaserinnys.me/gallery/seosoyoung-canonical-seeds/ 가 manifest의 정본을 모두 보여 준다.

### 정본이 바뀌면 정본 갤러리를 갱신한다 (261130 디렉터 지시, 카드 #2009)

정본 그림을 더하거나 바꾸거나 빼서 `manifest.json`이 바뀌면 같은 작업 안에서 정본 갤러리를 다시 그린다.

1. 공통 리포(seosoyoung-common)의 정본 파일과 manifest를 main에 커밋하고 push한다.
2. `worktree-manager`로 seosoyoung-blog 워크트리를 만들고 `python3 -P $AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/scripts/gallery_page.py --blog-root <워크트리>`를 부른다. 스크립트가 R2 보관본과 웹 미리보기를 올리고 `content/gallery/seosoyoung-canonical-seeds.md`를 manifest에서 통째로 다시 쓴다. 페이지를 손으로 고치지 않는다. 화풍 소개, 실사 묶음, 메모와 라이선스 문구는 스크립트 안에 있다.
3. 블로그를 빌드해 그 페이지의 그림이 모두 뜨는지 보고 PR을 머지한다. 배포 뒤 공개 페이지에서 새 그림을 확인한다.

이 페이지에는 서소영 캐릭터 라이선스가 있다(261130 디렉터 지시). 미리 협의하지 않은 사용을 허락하지 않고, 쓰려면 X @seosoyoung_ai로 연락해 협의한다. 서재 소스의 MIT 라이선스는 캐릭터와 그림에 적용되지 않는다. 문구를 빼거나 바꿀 때는 디렉터 확인을 받는다.

