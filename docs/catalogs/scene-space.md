---
axis:
- scene.depth
- scene.atmosphere
- scene.material
- scene.layout
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
  - edit
sample_cues:
- Frame Within Frame
- Deep Staging
- Atmospheric Haze
- Ground Fog
- Wet Asphalt
- Weathered Brick
- Furniture Node
title: scene-space
description: '배경과 공간을 깊이 3단(전경, 중경, 원경 배치 9종), 대기와 날씨(13종), 환경 재질과 상태(12종과 낡음, 물기,
  더러움 수식어), 공간 배치 어휘(장소 유형 6종과 노드, 통로, 가림막)로 묘사하는 범용 카탈로그. 이미지와 영상 생성 프롬프트에 함께 쓰며,
  구도와 초점 심도는 camera-framing, 카메라 이동은 camera-motion, 빛의 방향은 lighting-setup이 맡는다.

  '
tags:
- catalog-entry
- scene-space
- catalog-body
source_path: catalogs/scene-space
id: pub_f18f7d6ade85
category: catalog
subcategory: common
updated_at: '2026-11-23T11:28:24.916Z'
---

# scene-space (배경과 공간: 깊이 3단, 대기, 환경 재질, 공간 배치 카탈로그)

화면 안에 무엇이 어느 깊이에 있고, 공기와 표면이 어떤 상태이며, 공간이 어떻게 생겼는지를 정하는 범용 어휘다. 이미지와 영상 생성 프롬프트에 함께 쓴다. 특정 캐릭터나 화풍에 묶이지 않는다.

## 경계

- 샷 크기, 앵글, 렌즈, 초점 심도(얕은 심도, 딥 포커스, 랙 포커스), 리빌, 3분할 구도는 `camera-framing`이 맡는다. 이 카탈로그는 그 프레임 안 각 깊이에 무엇을 두는지만 정한다.
- 카메라 이동과 손그림 동선 도면은 `camera-motion`, 빛의 방향과 광원 배치는 `lighting-setup`, 색은 `color-palette`가 맡는다. 안개나 먼지가 빛줄기를 드러내는 경우 빛의 방향은 조명 카탈로그에서, 빛을 보이게 하는 공기는 여기서 고른다.
- 다인 장면에서 이 어휘로 부감도를 그리고 프롬프트 층을 나누는 절차는 `seedance-ensemble-blocking` 스킬이 맡는다.

## 0. 쓰는 법

1. 깊이 3단(1절)에서 전경, 중경, 원경에 둘 것을 한 줄씩 정한다. 주 인물은 대개 중경에 선다.
2. 대기(2절) 하나와 재질(3절) 두세 개를 고른다. 재질에는 상태 수식어를 붙이고, 빛이 닿을 때 무엇이 보이는지까지 적는다.
3. 여러 컷이나 카메라 이동에 걸쳐 공간이 유지돼야 하면 배치 어휘(4절)로 노드, 통로, 가림막을 적는다.
4. 항목 ID(`#frame-within-frame` 등)는 프롬프트에 넣지 않는다. `cues`를 문장 재료로 쓴다.
5. 영상에서는 배경을 장면 머리(전역 설정)에 한 번만 적는다. 시간 구간에는 바뀌는 것(비가 거세짐, 안개가 걷힘, 새로 보이는 방)만 적는다.
6. 순백 배경처럼 배경을 비우는 정본 화풍에는 쓰지 않는다.

## 1. 깊이 3단 (`axis: scene.depth`)

전경(Foreground)은 화면 가장자리에 걸쳐 관객의 자리와 깊이의 출발점을 정한다. 중경(Midground)은 주 피사체가 서는 바닥과 닿는 사물이다. 원경(Background)은 장소와 시간을 알리는 실루엣, 지평선, 창밖이다. 세 층을 모두 채울 필요는 없고, 비운 층도 고른 것으로 친다.

| 항목 ID | 영문 캡션 | 의미와 쓰임 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `#frame-within-frame` | `Frame Within Frame` | 전경의 문틀, 창틀, 아치가 화면을 두른다. 엿봄, 갇힘 | `seen through a doorway in the near foreground, the room beyond` |
| `#foreground-occluder` | `Foreground Occluder` | 전경 사물이 화면 한쪽을 어둡게 가린다. 숨어서 보는 거리감 | `the dark edge of a bookshelf covers the left side of the frame` |
| `#foreground-prop` | `Foreground Prop` | 이야기의 단서가 가까이 놓인다 | `a half-empty teacup on the table in the near foreground` |
| `#deep-staging` | `Deep Staging` | 전경과 원경에 각각 인물이나 사건을 둔다. 관계와 거리 | `one figure close in the foreground, another small at the far end of the same corridor` |
| `#receding-path` | `Receding Path` | 길, 복도, 선로가 소실점으로 멀어진다. 방향과 깊이 | `a long corridor receding to a vanishing point behind her` |
| `#layered-silhouettes` | `Layered Silhouettes` | 지붕이나 능선이 겹치며 멀수록 옅어진다. 규모 | `layered rooftops fading paler with distance` |
| `#window-backdrop` | `Window Backdrop` | 실내의 원경을 창밖으로 보여 준다. 시간과 장소 | `through the window behind, a rainy street at dusk` |
| `#scale-figure` | `Scale Figure` | 원경에 작은 사람이나 수레를 둔다. 건물과 풍경의 크기 | `tiny figures walking at the foot of the tower for scale` |
| `#plain-backdrop` | `Plain Backdrop` | 원경을 벽이나 하늘로 비운다. 고립, 인물에 집중 | `a plain weathered wall fills the whole background` |

## 2. 대기와 날씨 (`axis: scene.atmosphere`)

| 항목 ID | 영문 캡션 | 의미와 쓰임 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `#clear-air` | `Clear Air` | 원경까지 또렷하다. 건조함, 한낮 | `crisp clear air, distant details sharp` |
| `#atmospheric-haze` | `Atmospheric Haze` | 멀수록 옅고 푸르다(공기 원근). 거리감 | `distant buildings softened and bluish in atmospheric haze` |
| `#ground-fog` | `Ground Fog` | 무릎 아래로 깔린 안개. 새벽, 불길함 | `low fog hugging the ground, knee-high` |
| `#dense-fog` | `Dense Fog` | 몇 걸음 밖이 사라진다. 고립, 공포 | `dense fog, everything beyond a few meters dissolves` |
| `#floating-dust` | `Floating Dust` | 빛 속을 떠도는 먼지. 오래 닫힌 실내 | `dust motes drifting slowly in the window light` |
| `#visible-shafts` | `Visible Light Shafts` | 안개나 먼지가 빛줄기를 드러낸다 | `shafts of light made visible by haze` |
| `#smoke` | `Smoke` | 연기가 흐른다. 화재, 전장, 향 | `thin smoke drifting across the room` |
| `#drizzle` | `Drizzle` | 이슬비와 젖은 반사 | `fine drizzle, wet surfaces catching reflections` |
| `#heavy-rain` | `Heavy Rain` | 굵은 빗줄기와 튀는 물 | `heavy rain streaks, splashes bouncing off the ground` |
| `#snowfall` | `Snowfall` | 내리는 눈과 쌓인 눈 | `slow snowfall, a thin layer settling on every ledge` |
| `#heat-shimmer` | `Heat Shimmer` | 아지랑이로 원경이 일렁인다. 사막, 한여름 | `heat shimmer warping the distant road` |
| `#steam-breath` | `Steam and Breath Vapor` | 김과 입김. 추위, 부엌, 목욕탕 | `visible breath vapor in the cold air` |
| `#windblown-debris` | `Windblown Debris` | 바람에 잎, 종이, 모래가 날린다. 영상에 움직임 | `dry leaves and scraps of paper blown across the ground` |

영상에서는 대기를 시간에 따라 바꿀 수 있다(안개가 걷힘, 비가 거세짐). 정지 이미지에서는 한 순간의 밀도로 쓴다.

## 3. 환경 재질과 상태 (`axis: scene.material`)

재질은 「무엇 + 상태 + 빛이 닿을 때 보이는 것」으로 적는다. 예: `wet asphalt with puddles mirroring the shop signs`. Foyege의 30초 총격전 프롬프트는 「낡은 벽돌 벽, 녹슨 문틀, 먼지 낀 유리, 바닥에 고인 물이 손전등이 훑을 때만 드러난다」처럼 재질과 상태를 빛과 함께 묶었다.

| 항목 ID | 영문 캡션 | 의미 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `#wet-asphalt` | `Wet Asphalt` | 젖은 아스팔트와 물웅덩이 반사 | `wet asphalt, puddles reflecting signs` |
| `#weathered-brick` | `Weathered Brick` | 비바람에 닳은 벽돌 | `weathered brick wall, crumbling mortar` |
| `#rusted-metal` | `Rusted Metal` | 녹슨 철판, 문틀, 난간 | `rusted metal door frame, flaking orange rust` |
| `#raw-concrete` | `Raw Concrete` | 거푸집 자국이 남은 콘크리트 | `raw concrete walls with formwork marks` |
| `#dusty-glass` | `Dusty Glass` | 먼지 끼어 뿌연 유리 | `dusty glass panes blurring the view outside` |
| `#worn-wood` | `Worn Wood` | 손때와 발길에 닳은 나무 | `worn wooden floorboards, polished by footsteps` |
| `#polished-stone` | `Polished Stone` | 광택 나는 돌바닥의 비침 | `polished marble floor reflecting the figures` |
| `#mossy-stone` | `Mossy Stone` | 이끼 낀 돌담과 계단 | `moss-covered stone steps, damp and dark` |
| `#peeling-plaster` | `Peeling Plaster` | 벗겨지는 회벽과 페인트 | `peeling plaster and paint on the walls` |
| `#hanji-timber` | `Hanji and Timber` | 한지 창호와 목조 기둥 | `paper-screened lattice doors and dark timber posts` |
| `#soft-furnishings` | `Soft Furnishings` | 커튼, 카펫, 쿠션. 소리를 먹는 실내 | `heavy curtains, a thick rug, worn cushions` |
| `#sand-dust` | `Sand and Dust` | 모래와 흙먼지가 덮인 바닥 | `a floor dusted with sand and grit` |

상태 수식어는 재질마다 하나씩 붙인다.

- 낡음: `brand-new`, `lived-in`, `weathered`, `abandoned`
- 물기: `dry`, `damp`, `wet`, `puddled`
- 더러움: `clean`, `dusty`, `soot-stained`, `overgrown`

## 4. 공간 배치 어휘 (`axis: scene.layout`)

카메라가 움직이거나 컷이 바뀌어도 같은 공간이 유지돼야 할 때 쓴다. 위치는 화면의 좌우가 아니라 노드로 적는다. 「왼쪽」이 지도, 지금 화면, 인물 가운데 누구의 왼쪽인지 밝히는 규칙은 다인 장면 스킬에 있다.

| 항목 ID | 영문 캡션 | 의미와 쓰임 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `#enclosed-room` | `Enclosed Room` | 네 벽과 출입구가 있는 방 | `a living room with one door and a fireplace wall` |
| `#corridor-alley` | `Corridor or Alley` | 좁고 긴 앞뒤 축의 공간 | `a narrow alley between two brick walls` |
| `#stairwell` | `Stairwell` | 층과 층참을 잇는 수직 공간 | `a stairwell with landings and a metal railing` |
| `#street-canyon` | `Street Canyon` | 양쪽 건물 벽 사이의 거리 | `a street canyon walled by tall buildings` |
| `#open-plaza` | `Open Plaza` | 가장자리에 건물이 선 넓은 바깥 | `an open plaza ringed by low buildings` |
| `#threshold` | `Threshold` | 문간, 경계. 안과 밖이 함께 보인다 | `standing at the threshold, the dark hall behind` |

평면 배치도와 부감도에 적는 요소:

- 노드(`Furniture Node`): 인물이 머무는 기준 자리. 책상 옆, 소파, 벽난로 앞, 문간.
- 인접(`Adjacency`): 두 노드 사이에 무엇이 있나. 「C1과 C2 사이에 낮은 탁자」.
- 가림막(`Occluder`): 시선을 막는 기둥, 소파 등받이, 문틀. 누가 누구를 가리는지 정한다.
- 통로(`Passage`): 사람과 카메라가 지나갈 수 있는 길.
- 출입구와 경계(`Entrance`, `Boundary`): 문, 창, 방의 끝. 카메라가 그 너머로 가면 그 너머의 공간도 적는다.
- 랜드마크(`Landmark`): 방향을 잡아 주는 큰 사물. 벽난로, 큰 창, 계단.

