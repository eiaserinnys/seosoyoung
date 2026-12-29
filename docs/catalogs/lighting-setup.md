---
axis:
- light.setup
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
  - edit
sample_cues:
- 08 Loop Lighting
- 09 Rembrandt lighting
- 10 Butterfly / Paramount lighting
- 11 Split lighting
- 14 Clamshell lighting
- 19 Dual rim lighting
- 23 Wall bounce light
title: lighting-setup
description: '인물, 캐릭터, 장면의 빛을 광원의 방향(01~07), 초상 조명 배치(08~14: 루프, 렘브란트, 버터플라이, 스플릿,
  쇼트, 클램쉘), 다중 광원과 분위기(15~20: 키+필, 하이키, 로우키, 림라이트), 실용광과 반사광(21~25: 창문광, 스포트라이트, 벽/바닥
  반사, 촛불) 25가지 용어로 정하는 조명 카탈로그.

  '
tags:
- catalog-entry
- lighting-setup
- lighting-reference
- skill-body
source_path: catalogs/lighting-setup
id: pub_31f046cce67f
category: catalog
subcategory: common
updated_at: '2026-10-26T01:26:37.905Z'
---

# lighting-setup (조명 방향과 광원 배치 25선 카탈로그)

인물, 캐릭터, 장면의 빛을 광원의 방향, 개수, 반사 방식 용어로 정해 이미지 생성 프롬프트나 장면 연출에 적는다. 인물 포트레이트, 캐릭터 썸네일, 에디토리얼 일러스트, 실사 컷의 프롬프트를 작성할 때 아래 25가지 조명 방향과 배치 용어를 참고한다. 막연하게 `cinematic lighting`이나 `dramatic light`만 적기보다 아래 표의 영어 프롬프트 표기(또는 일본어 원문 표기)로 광원의 위치, 개수, 반사 방식을 구체적으로 지정하면 의도한 입체감과 분위기를 정밀하게 제어할 수 있다.

## 쓰는 곳과 쓰지 않는 곳

- 쓴다: 이미지 생성 프롬프트(`gpt-image-gen`, `gallery-post`, 미드저니, 아티클 삽화, 캐릭터 썸네일)에 조명을 지정할 때. HTML 안의 캔버스, WebGL, 3D 장면이나 일러스트성 SVG 장면에서 광원과 그림자 방향을 정할 때.
- 색은 `color-palette` 카탈로그과 함께 정한다. 이미지 생성 프롬프트에서 둘을 함께 정하는 순서는 `gpt-image-gen` 「프롬프트에 색과 빛 지정」, HTML 안의 그림은 `html-make` 「그림의 배색과 조명」이 정본이다.
- 쓰지 않는다: 정본 화풍이 빛을 정한 스킬(`generate-chibi-seosoyoung`의 최소 명암 라인아트). 외부 프롬프트를 그대로 옮기는 경우(`gallery-post` scrapped 모드)에는 원본의 조명 지시를 바꾸지 않는다.

## 원본 자료

- 원본 레퍼런스 시트 제목: `AI動画で使える 光の演出100選 1/4 光の方向・配置 | 撮影・AI生成向け` (100선 가운데 1/4 시트, 빛의 방향과 배치 25선)
- 로컬 원본 이미지: `$AGENT_COMMON_FILES_DIR/skills/lighting-reference/references/lighting-direction-placement-25.png`
- R2 원본 이미지 URL: https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/lighting-100/lighting-direction-placement-25.png

![조명 연출 25선 (빛의 방향과 배치)](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/lighting-100/lighting-direction-placement-25.png)

## 네 갈래

- 기본 방향(01~07): `Front light`, `45° key`, `Side light`, `Rear side light`, `Backlight`, `Top light`, `Underlight`
- 포트레이트 고전 패턴(08~15): `Loop lighting`, `Rembrandt`, `Butterfly`, `Split lighting`, `Broad lighting`, `Short lighting`, `Clamshell`, `Cross lighting`
- 광원 수와 에지/배경 분리(16~22): `Three-point`, `Two-point`, `Single light`, `Dual rim`, `Hair light`, `Shoulder rim`, `Background spot`
- 실내 반사광(23~25): `Wall bounce`, `Floor bounce`, `Ceiling bounce`

## 빛의 방향과 배치 25선 일람표

| 번호 | 일본어 원문 | 영어 프롬프트 표기 | 한국어 명칭 | 광원 배치와 연출 특징 |
|---|---|---|---|---|
| 01 (`#item-01`) | 正面光 | `Front light` | 정면광 | 카메라 정면에서 피사체를 똑바로 비추는 빛. 얼굴 전체가 고르게 밝고 그림자가 거의 없으며, 눈동자 중앙에 또렷한 캐치라이트가 맺혀 깔끔하고 단정한 인상을 준다. |
| 02 (`#item-02`) | 斜め前45度 | `45° key` (`45-degree key light`) | 전방 45도 키라이트 | 정면에서 옆으로 45도 비켜난 위치에서 비추는 기본 입체 조명. 빛을 받는 쪽 볼은 밝고 반대쪽 볼과 코 옆에 자연스러운 음영이 생겨 얼굴 윤곽이 입체적으로 살아난다. |
| 03 (`#item-03`) | 真横の光 | `Side light` | 측면광 | 피사체의 정측면(90도 옆)에서 비추는 빛. 얼굴 한쪽은 밝게 드러나고 반대쪽은 깊은 그늘에 잠기며, 콧날과 광대의 입체감과 명암 대비가 강하게 강조된다. |
| 04 (`#item-04`) | 斜め後ろの光 | `Rear side light` | 후방 대각선광 (3/4 역광) | 피사체 뒤쪽 대각선에서 비추는 빛. 머리카락과 볼, 어깨 가장자리에 밝은 윤곽선(에지라이트)이 맺히고 얼굴 정면은 은은한 그늘에 놓여 배경과의 분리감과 깊이감을 만든다. |
| 05 (`#item-05`) | 真後ろの光 | `Backlight` | 역광 | 피사체 바로 뒤에서 카메라 쪽을 향해 비추는 빛. 배경 중앙과 머리카락, 어깨 테두리가 강하게 빛나고 얼굴 정면은 어두운 실루엣에 가깝게 가라앉아 극적이고 신비로운 분위기를 연출한다. |
| 06 (`#item-06`) | 真上の光 | `Top light` | 상단광 (정수리광) | 머리 바로 위에서 수직으로 내리쬐는 빛. 정수리와 앞머리, 콧등, 광대 윗면만 밝고 눈자위와 코 아래, 목에 짙은 그림자가 드리워져 무겁고 긴장감 있는 인상을 준다. |
| 07 (`#item-07`) | 下からの光 | `Underlight` | 하단광 | 피사체 아래쪽에서 위로 올려 비추는 빛. 턱과 입술 아래, 코 밑면, 목이 밝게 빛나고 이마와 정수리 쪽으로 그림자가 올라가 자연광과 반대되는 기묘하고 비현실적인 긴장감을 만든다. |
| 08 (`#item-08`) | ループ照明 | `Loop lighting` | 루프 조명 | 인물 촬영의 대표적인 기본 조명. 정면 대각선 위쪽에서 비추어 코 옆에서 볼 쪽으로 작은 고리(루프) 모양의 그림자가 살짝 떨어지게 하며, 과하지 않고 자연스러운 입체감을 살린다. |
| 09 (`#item-09`) | レンブラント照明 | `Rembrandt` (`Rembrandt lighting`) | 렘브란트 조명 | 빛을 받지 않는 어두운 쪽 볼의 눈 아래에 역삼각형 모양의 밝은 빛 패치(Rembrandt triangle)가 맺히도록 배치하는 조명. 고전 회화처럼 깊고 중후하며 드라마틱한 입체감을 준다. |
| 10 (`#item-10`) | バタフライ照明 | `Butterfly` (`Butterfly lighting`) | 버터플라이 조명 | 카메라 정면 위쪽에서 얼굴을 향해 내리비추어 코 바로 아래에 나비 모양의 대칭 그림자를 만드는 뷰티 조명. 광대뼈와 턱선 아래에 대칭 음영이 잡혀 얼굴선이 갸름하고 또렷해 보인다. |
| 11 (`#item-11`) | スプリット照明 | `Split lighting` | 스플릿 조명 (반분할 조명) | 얼굴 정중앙(미간, 콧대, 입술, 턱)을 기준으로 좌우 절반을 정확히 가르는 조명. 한쪽 절반만 밝히고 나머지 절반은 어두운 그림자로 두어 강렬하고 진지한 캐릭터성을 강조한다. |
| 12 (`#item-12`) | ブロード照明 | `Broad lighting` | 브로드 조명 | 피사체의 얼굴이 살짝 돌아가 있을 때, 카메라에 더 넓게 보이는 쪽(가까운 쪽 볼)에 주광을 비추는 조명. 밝은 면적이 넓어 얼굴이 한층 환하고 풍성해 보인다. |
| 13 (`#item-13`) | ショート照明 | `Short lighting` | 쇼트 조명 | 피사체의 얼굴이 살짝 돌아가 있을 때, 카메라에서 덜 보이는 먼 쪽 볼에 주광을 비추고 카메라 쪽 넓은 볼에는 음영을 두는 조명. 얼굴 윤곽이 갸름해 보이고 분위기 있는 음영이 살아난다. |
| 14 (`#item-14`) | クラムシェル照明 | `Clamshell` (`Clamshell lighting`) | 클램쉘 조명 | 조개껍데기처럼 위쪽 주광과 아래쪽 보조광(또는 반사판)으로 얼굴을 위아래에서 감싸 비추는 뷰티 조명. 눈 밑과 턱 아래의 그림자를 부드럽게 지워 피부가 매끄럽고 화사하게 표현된다. |
| 15 (`#item-15`) | クロス照明 | `Cross lighting` | 크로스 조명 (교차 조명) | 피사체의 앞쪽 대각선과 반대편 뒤쪽 대각선에서 두 빛이 서로 교차하도록 비추는 조명. 한쪽 얼굴의 입체 음영과 반대쪽 머리카락, 어깨의 밝은 림라이트가 동시에 살아난다. |
| 16 (`#item-16`) | 三点照明 | `Three-point` (`Three-point lighting`) | 3점 조명 | 주광(Key light), 보조광(Fill light), 역광(Back/Rim light) 세 개를 조합한 정석 조명. 얼굴의 입체감, 부드러운 암부 디테일, 배경과의 외곽 분리가 균형 있게 완성된다. |
| 17 (`#item-17`) | 二点照明 | `Two-point` (`Two-point lighting`) | 2점 조명 | 주광(Key light)과 보조광(Fill light 또는 Rim light) 두 개만 사용하는 조명. 3점 조명보다 세팅이 간결하면서도 주광의 방향성과 반대쪽 음영의 균형을 깔끔하게 잡아준다. |
| 18 (`#item-18`) | 一灯ライティング | `Single light` (`Single-light setup`) | 단일광 (원라이트) | 보조광 없이 단 하나의 광원만 사용하는 조명. 배경과 암부가 짙게 가라앉고 빛이 닿는 얼굴 부위만 선명하게 떠올라 명암 대비가 깊고 피사체로 시선이 강하게 집중된다. |
| 19 (`#item-19`) | 両側リムライト | `Dual rim` (`Dual rim lighting`) | 양측 림라이트 | 피사체 뒤쪽 좌우 양편에서 동시에 비추는 대칭 에지 조명. 머리카락 양옆과 양쪽 어깨선을 따라 대칭 하이라이트 테두리가 그려져 인물이 어두운 배경에서 또렷하게 부각된다. |
| 20 (`#item-20`) | ヘアライト | `Hair light` | 헤어라이트 | 정수리와 머리카락 윗결, 옆결에 하이라이트를 주기 위해 위나 뒤쪽에서 비추는 부분 조명. 어두운 머리카락이 배경에 묻히지 않고 윤기와 머릿결의 입체감이 살아난다. |
| 21 (`#item-21`) | 肩のエッジ光 | `Shoulder rim` (`Shoulder rim light`) | 어깨 에지광 (숄더 림라이트) | 어깨와 목선의 능선을 따라 얇고 선명한 빛의 테두리가 맺히도록 비추는 조명. 어두운 배경 앞에서도 상반신 실루엣과 옷깃 라인이 명확히 분리된다. |
| 22 (`#item-22`) | 背景スポット | `Background spot` (`Background spotlight`) | 배경 스포트라이트 | 피사체 뒤쪽 배경 중앙에 원형 스포트라이트를 비추어 인물 뒤로 후광 같은 밝은 그라데이션을 만드는 조명. 인물 외곽의 대비를 살리고 시선을 중앙으로 자연스럽게 모은다. |
| 23 (`#item-23`) | 壁からの反射光 | `Wall bounce` (`Wall bounce light`) | 벽 반사광 (월 바운스) | 조명을 인물에 직접 쏘지 않고 옆 벽면에 반사시켜 넓고 은은하게 돌아 들어오게 한 빛. 직사광 특유의 날카로운 그림자 없이 창가 실내광처럼 부드러운 측면 그라데이션이 맺힌다. |
| 24 (`#item-24`) | 床からの反射光 | `Floor bounce` (`Floor bounce light`) | 바닥 반사광 (플로어 바운스) | 바닥면에서 반사되어 아래에서 위로 은은하게 올라오는 빛. 직접 쏘는 하단광(07 Underlight)과 달리 기괴하지 않고, 턱 밑과 목의 그늘을 부드럽게 밝혀 투명하고 화사한 인상을 준다. |
| 25 (`#item-25`) | 天井からの反射光 | `Ceiling bounce` (`Ceiling bounce light`) | 천장 반사광 (실링 바운스) | 천장에 빛을 반사시켜 공간 전체에 위에서 아래로 고르게 확산시킨 조명. 배경과 인물이 함께 밝아지고 그림자 경계가 매우 부드러워 자연스러운 실내 분위기를 낸다. |

## 서소영 화풍별 라이팅 적용 시트

서소영을 그릴 때는 위 25선 가운데 인물 포트레이트의 핵심 열두 가지(`01 Front Light`, `08 Loop Lighting`, `09 Rembrandt`, `10 Butterfly`, `11 Split Lighting`, `13 Short Lighting`, `06 Top Light`, `07 Underlight`, `05 Backlight`, `19 Dual Rim`, `22 Background Spot`, `23 Wall Bounce`)를 네 화풍(일러스트, 실사, 선화, PAS)의 서소영에게 직접 입힌 시트를 함께 참고한다.

- 스킬: `seosoyoung-canon` 「라이팅 적용 시트」
- 로컬: `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/lighting/{illustration,realistic,lineart,pas}-lighting-12.png`
- R2: `https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seosoyoung-canon/lighting/{illustration,realistic,lineart,pas}-lighting-12.png`

## 프롬프트 작성 시 조명 조합 팁

- **기본 얼굴 음영 설계**: 정돈된 뷰티 톤이나 웹툰 표지처럼 깨끗한 얼굴이 목적이면 `Front light` (01), `Clamshell lighting` (14), `Ceiling bounce light` (25)를 쓰고, 자연스러운 입체감은 `45° key light` (02), `Loop lighting` (08), `Short lighting` (13)을 쓴다. 중후하거나 극적인 인상은 `Rembrandt lighting` (09), `Split lighting` (11), `Single light` (18)로 지정한다.
- **윤곽 분리와 포인트 보강**: 어두운 배경이나 실내 컷에서 검은 머리카락과 어두운 의상이 배경에 묻히지 않게 하려면 주광 뒤에 `with subtle hair light (20) and shoulder rim light (21)` 또는 `dual rim lighting (19)`을 함께 적는다.
- **실내 자연광 재현**: 스튜디오 직사광 느낌을 피하고 싶을 때는 `Wall bounce light` (23), `Floor bounce light` (24), `Ceiling bounce light` (25)를 조합해 빛이 벽이나 천장을 타고 부드럽게 감싸는 질감을 지정한다.

