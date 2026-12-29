---
axis:
- camera.motion
- edit.transition
applies_to:
  media:
  - video
  operations:
  - plan
  - generate
  - edit
sample_cues:
- Dolly in / Dolly out / Vertigo effect (Dolly zoom)
- Truck left / Tracking shot / Orbit 360 / Arc shot
- Crane up / Jib down / Whip pan / Handheld / FPV drone
- Yaw / Pitch / Roll
- Slow motion / Speed ramp / Time-lapse / Freeze frame
- Match cut / Jump cut / Whip transition / One take
- Wipe / Smash cut / J-cut / L-cut
title: camera-motion
description: 'AI 영상 생성(Seedance 등)과 코드로 그리는 영상(Remotion 등), 콘티 연출을 위한 카메라 무빙 기법 19선(01~18,
  46: 달리, 트래킹, 오빗, 크레인, 휩 팬, FPV 등), 카메라 3축 회전(Yaw, Pitch, Roll), 시간 연출 4선(47~50:
  슬로 모션, 스피드 램프, 타임랩스, 프리즈 프레임), 5단 카메라 프롬프트 공식, 장면 전환 13선(37~45, 51~54: 매치 컷, 점프
  컷, 휩 전환, 원테이크, 와이프, 스매시 컷, J컷, L컷 등)과 일본어 명칭 대조를 정의한다.

  '
tags:
- catalog-entry
- camera-motion
- skill-body
- seedance-video-gen
- camerawork
- camera-movement
- transition
source_path: catalogs/camera-motion
id: pub_bd2b525697bc
category: catalog
subcategory: common
updated_at: '2026-10-27T12:01:41.194Z'
---

# camera-motion (카메라 무빙, 3축 회전, 시간 연출, 장면 전환 및 5단 프롬프트 공식)

> **직교 분리 안내**: 정지 샷 크기와 앵글(19~29), 렌즈 화각과 초점 및 3분할 구도(30~36)는 정지 이미지와 영상이 함께 쓰는 `camera-framing` 카탈로그로 통합되었다. 영상 프롬프트를 짤 때는 `camera-framing`에서 시작/도착 프레이밍을 고르고, 본 카탈로그(`camera-motion`)에서 카메라 이동 궤적(01~18, 46), 3축 회전(`Yaw`/`Pitch`/`Roll`), 시간 연출(47~50), 장면 전환(37~45, 51~54)을 골라 아래 4절의 5단 공식으로 결합한다.

# 카메라워크와 장면 전환 (충무로마피아 45선과 showheyohtaki 보강 9선)

`@chungmuromafia`(마피)의 X 포스트(「한눈에 보는 카메라 문법」 시리즈)와 인용 아티클(「AI영상 100시간 아껴주는 아티클」), AI 카메라 무빙 5단 프롬프트 공식, 그리고 `@showheyohtaki`의 「카메라워크와 전환 치트시트 24」(3-7절)를 결합한 동영상 연출 카탈로그다. Seedance 등 AI 동영상 모델에 카메라 동선, 렌즈와 초점, 시간 연출, 장면 전환을 지시할 때 이 카드의 용어와 절차를 그대로 사용한다. 코드로 그리는 영상(Remotion, HTML 애니메이션)도 같은 이름과 번호를 쓴다(4절 끝).

## 1. AI 영상 연출의 4대 실전 원칙

### 1-1. 지름길은 '해줘'가 아니라 '알려줘' (레퍼런스 역분석)

일상어로 *"멋있게 돌려줘"*, *"맞는 각도 맞아? 다시 해봐"*처럼 모호하게 반복 지시하면 모델은 구도를 제대로 잡지 못한다.
- **역분석 워크플로**: 따라 하고 싶은 레퍼런스 영상이나 목표 프레임을 AI에게 먼저 보여주고 ***"이 장면은 어떤 카메라 기법과 렌즈, 각도로 찍은 건지 촬영 전문 용어로 알려줘"***라고 먼저 묻는다.
- 예시 질문: *"496 프레임에서 인물이 카메라를 정면으로 보는데 뒤 배경이 흐려지는 걸 뭐라고 해? 지금 카메라가 바라보는 각도는 몇 도야?"*
- AI에게서 얻어낸 전문 용어(예: `Shallow focus`, `Yaw +10, Pitch -15`, `Low-angle 12mm wide orbit`, `Match on action`)로 프롬프트를 다시 쓰면 10번 이내의 시도로 원하는 구도를 정확히 얻을 수 있다. 설명이 너무 난해하면 *"다섯 살도 이해할 수 있게 비유해서 알려줘"*로 개념을 먼저 파악한다.

### 1-2. 프레임 바이 프레임(Frame-by-Frame) 관찰과 예비 동작

사람의 눈은 1초(30프레임 또는 60프레임) 중 단 1프레임만 물리적으로 어색해도 이질감을 느낀다.
- 레퍼런스 영상을 분석할 때는 그냥 재생하지 말고 **프레임 단위(1프레임씩 이전/다음)**로 넘겨 보며 동작이 바뀌는 찰나를 확인한다.
- **예비 동작(Anticipation)과 반동(Follow-through)**: 고수의 영상은 캐릭터가 달려 나가기 직전 몇 프레임 동안 힘을 모으느라 몸을 낮추고 부들부들 떠는 예비 동작이 들어간다. 착지 후 펀치를 날릴 때도 바닥에 닿으며 살짝 미끄러지는 반동 뒤에 주먹이 나간다. 프롬프트를 쓸 때도 본 동작만 적지 말고 `briefly trembles while gathering strength before dashing`(예비 동작)과 `slides slightly on landing before throwing a heavy punch`(착지 반동)를 함께 적는다.

### 1-3. 말로 설명하기 힘든 동선은 웹 그림판(tldraw) 스토리보드로

복잡한 격투 타격 궤적이나 두 인물 사이를 뚫고 지나가는 원테이크 카메라 동선은 텍스트만으로 설명하기 어렵다.
- 이럴 때는 `tldraw.com` 같은 간단한 드로잉 도구로 피사체 위치와 카메라 이동 화살표, 순서 번호(1, 2, 3)를 그린 도면을 레퍼런스 이미지(`@Image1`)로 함께 넣는다.
- 핵심 지시문: ***"이 스토리보드 도면대로 찍어줘. 광각(Wide lens 12mm)으로 찍고, 컷 없이 원테이크(One take)로 이어 찍어야 해."***

![원테이크 오비트와 손 트래킹 스토리보드 예시](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/onetake-orbit-storyboard.jpg)

위 예시처럼 `[1. 도둑과 릴리 사이 카메라 오비트] -> [2. 뻗는 손을 트래킹하면서 오비트] -> [3. 도둑 정면 앞으로 연결]`처럼 카메라 궤적을 화살표로 그려 주면 입체적인 원테이크 액션이 나온다.

### 1-4. 밋밋한 영상을 쫀득하게 살리는 5가지 디테일

생성된 영상이 어딘가 심심하고 기계적으로 보일 때는 아래 다섯 가지 요소를 프롬프트와 후반 작업에 추가한다.

1. **모션 블러 (`Motion blur`)**: 빠른 이동, 휩 팬, 타격 순간에 궤적을 따라 잔상이 남도록 `directional motion blur on fast swing`을 명시한다.
2. **카메라 흔들림 (`Camera shake / Handheld`)**: 착지, 폭발, 타격 순간에 미세한 충격 진동(`subtle handheld camera shake on impact`)을 넣어 무게감을 살린다.
3. **미세한 모션 (`Micro-motion`)**: 인물이 서 있거나 대사 중일 때도 완전히 얼어붙지 않도록 호흡, 머리카락과 옷자락 흔들림, 미세한 시선 이동을 유지한다.
4. **가속 곡선 (`Speed ramp / Ease-in-out`)**: 카메라와 피사체가 일정한 속도로 움직이면 지루하다. 천천히 시작해 타격/전환 순간에 급가속한 뒤 부드럽게 감속하는 속도 곡선(`smooth ease-in, rapid speed ramp during the orbit, then slow settle`)을 준다.
5. **연속적인 표정 변화와 검증된 모션 베이스**: 텍스처를 단순 교체하는 방식보다 안면 근육이 연속으로 이어지는 표정 변화(셰이프키 개념: 0 기본 표정에서 1 웃는 표정으로 점진 전환)와 리깅된 뼈대 기반의 무게 중심 이동(Mixamo 등 기본 모션 베이스)이 살아 있어야 자연스럽다.

## 2. 카메라 3축 회전 조종 (`Yaw` / `Pitch` / `Roll`)

카메라의 위치 이동(달리, 트럭, 페데스탈)과 별개로, **카메라가 제자리에서 고개를 돌리는 세 가지 회전 각도**를 숫자로 지시할 때 사용한다.

![카메라가 도는 세 가지 방향: 요(Yaw), 피치(Pitch), 롤(Roll)](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/yaw-pitch-roll-diagram.jpg)

| 축 이름 | 한글/영문 | 회전 방향 | 부호와 화면 변화 예시 | 프롬프트 지시 예시 |
|---|---|---|---|---|
| **요** | `Yaw` | 좌우로 고개 돌리기 (수평 회전) | `Yaw +12°`: 카메라가 오른쪽을 봐서 장면이 화면 오른쪽으로 열림 (`Yaw +10` 등) | `camera yaw +10 degrees to the right` |
| **피치** | `Pitch` | 위아래로 고개 숙이기/들기 (수직 회전) | `Pitch -15°`: 카메라가 아래로 숙여 지평선이 화면 위쪽으로 올라감 | `camera pitch -15 degrees looking down` |
| **롤** | `Roll` | 렌즈 축을 중심으로 옆으로 기울이기 | `Roll +12°`: 화면 수평선 자체가 비스듬히 기울어짐 (더치 앵글 효과) | `camera roll +12 degrees Dutch tilt` |

## 3. 한눈에 보는 카메라 문법 54선

`@chungmuromafia`의 3x3 비교 영상 5편에 수록된 45가지 카메라 문법(01~45)에, `@showheyohtaki` 치트시트 24에만 있는 9가지(46~54)를 더한 목록이다. 각 항목의 영문 키워드를 Seedance 타임블록 프롬프트에 그대로 조합해 쓴다.

### 3-1. 기본 움직임 (01~09) - 카메라가 어떻게 움직이나

- 비교 영상: [camerawork-1-basic-moves.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-1-basic-moves.mp4)
- 3x3 비교 시트:
![기본 움직임 01~09 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-1-basic-moves.jpg)

| 번호 | 한글명 | 영문 키워드 | 카메라 동작 원리 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 01 | **팬** | `Pan` (`Pan left / right`) | 카메라는 제자리에 두고 수평(좌우)으로 고개만 돌림 | 주변 공간 훑기, 시선 이동 (`slow pan right across the room`) |
| 02 | **틸트** | `Tilt` (`Tilt up / down`) | 카메라는 제자리에 두고 수직(위아래)으로 고개만 들거나 숙임 | 인물의 전신이나 거대한 건물을 아래에서 위로 훑기 (`tilt up from boots to face`) |
| 03 | **달리 인** | `Dolly in` | 카메라 몸체 자체가 피사체를 향해 앞으로 다가감 | 인물에게 깊이 몰입, 원근감이 자연스럽게 변함 (`smooth dolly in toward the character`) |
| 04 | **달리 아웃** | `Dolly out` (`Pull back`) | 카메라 몸체 자체가 피사체에서 뒤로 물러남 | 인물이 처한 고립감이나 주변 상황 드러내기 (`dolly out revealing the vast arena`) |
| 05 | **트럭** | `Truck` (`Truck left / right`) | 카메라가 정면을 본 채 옆으로 평행 이동 | 가로지르는 공간감과 전경/배경의 시차(패럴랙스) 강조 (`truck right parallel to the table`) |
| 06 | **페데스탈** | `Pedestal` (`Pedestal up / down`) | 카메라 각도는 수평으로 유지한 채 몸체 높이를 위아래로 수직 이동 | 틸트와 달리 왜곡 없이 눈높이만 상승/하강 (`pedestal up keeping level horizon`) |
| 07 | **크레인** | `Crane` (`Crane up / Jib shot`) | 카메라가 높이 솟구쳐 오르며 동시에 아래를 내려다봄 | 웅장한 도입부나 결말, 전장 전체 조망 (`crane up high while tilting down on the subject`) |
| 08 | **오비트** | `Orbit` (`Arc shot`) | 피사체를 중심에 두고 카메라가 둘레를 원을 그리며 회전 | 입체감 극대화, 영웅적 순간이나 대치 장면 강조 (`360-degree orbit around the character`) |
| 09 | **롤** | `Roll` | 렌즈 광축을 중심으로 카메라가 빙글 회전 | 중력 상실, 현기증, 비현실적 공간 왜곡 (`slow clockwise camera roll`) |

### 3-2. 특수 움직임 (10~18, 46) - 렌즈, 속도, 시점으로 만드는 움직임

- 비교 영상: [camerawork-2-special-moves.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-2-special-moves.mp4)
- 3x3 비교 시트:
![특수 움직임 10~18 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-2-special-moves.jpg)

| 번호 | 한글명 | 영문 키워드 | 카메라 동작 원리 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 10 | **줌 인** | `Zoom in` (`Snap zoom`) | 카메라 위치는 그대로 두고 렌즈 초점 거리만 당김 | 달리 인과 달리 공간 원근 변화 없이 피사체와 배경이 함께 압축 확대됨 (`fast zoom in on the face`) |
| 11 | **달리 줌** | `Dolly zoom` (`Vertigo effect`) | 카메라는 뒤로 물러나면서(Dolly out) 렌즈는 줌 인(또는 그 반대) | 인물 크기는 그대로인데 배경만 급격히 커지거나 멀어지는 충격/현기증 효과 (`dolly zoom vertigo effect, background expands`) |
| 12 | **트래킹** | `Tracking` (`Side tracking`) | 움직이는 인물 옆에서 나란히 같은 속도로 달리며 촬영 | 질주감과 역동적인 측면 모션 전달 (`side-profile tracking shot running alongside`) |
| 13 | **리딩** | `Leading` (`Backward tracking`) | 앞으로 걸어오는 인물 앞에서 카메라가 같은 속도로 뒷걸음질치며 촬영 | 인물의 표정과 전진 에너지를 정면에서 포착 (`leading shot pulling backward ahead of the walking character`) |
| 14 | **팔로우** | `Follow` (`Following shot`) | 앞으로 나아가는 인물의 등 뒤를 일정 거리로 따라가며 촬영 | 인물이 마주할 세계로 시청자를 함께 데려가는 몰입감 (`over-the-back follow shot chasing the character`) |
| 15 | **휩 팬** | `Whip pan` (`Swish pan`) | 카메라를 순식간에 휙 돌려 강한 가로 모션 블러를 만듦 | 급격한 시선 전환, 속도감과 타격감 부여 (`whip pan to the left with heavy motion blur`) |
| 16 | **핸드헬드** | `Handheld` | 손에 들고 찍는 듯한 불규칙하고 생생한 흔들림 | 다큐멘터리 같은 현장감, 불안, 전투의 급박함 (`gritty handheld camera movement with natural shake`) |
| 17 | **드론 샷** | `Drone` (`Aerial pull-back`) | 하늘 높이 대각선 뒤쪽으로 솟아오르며 광활한 전경을 공개 | 스케일 확장, 세계관 무대 제시 (`sweeping drone shot rising high to reveal the city`) |
| 18 | **1인칭 시점** | `POV` (`First-person POV`) | 인물의 눈 위치에서 직접 걸어가며 자신의 손과 앞 풍경을 봄 | 시청자가 직접 행동하는 듯한 극도의 체감 (`first-person POV walking forward with hands visible`) |
| 46 | **FPV 드론** | `FPV drone shot` | 레이싱 드론을 1인칭으로 조종하듯 지면 가까이 빠르게 돌진하며 몸체를 기울여 선회함. 높이 솟아 전경을 여는 17 드론 샷과 달리 공간 안을 뚫고 지나감 | 질주감과 속도감, 좁은 틈 통과 (`fast FPV drone shot diving low through the street, banking between the trees`) |

### 3-3. 샷 크기와 앵글 (19~27) - 얼마나, 어디서 보나

- 비교 영상: [camerawork-3-shot-size-angle.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-3-shot-size-angle.mp4)
- 3x3 비교 시트:
![샷 크기와 앵글 19~27 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-3-shot-size-angle.jpg)

| 번호 | 한글명 | 영문 키워드 | 화면에 담기는 범위와 각도 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 19 | **익스트림 롱 샷** | `Extreme long shot` (`ELS`) | 장소 전체가 주인공이고 인물은 아주 작게 보임 | 배경 세계관 소개, 거대한 자연/도시 속 고독 (`extreme long shot of tiny figure in vast desert`) |
| 20 | **풀 샷** | `Full shot` (`Wide full body`) | 인물의 머리부터 발끝까지 전신이 화면에 다 들어옴 | 체형, 코스튬 전체, 전신 액션과 춤 동작 시연 (`full body shot head to toe`) |
| 21 | **미디엄 샷** | `Medium shot` (`Waist up`) | 인물의 허리 위 상반신을 담음 | 표정과 상체 제스처, 대화를 균형 있게 전달 (`medium shot from the waist up`) |
| 22 | **클로즈업** | `Close-up` (`CU`) | 얼굴이 화면을 가득 채움 | 미세한 감정 변화와 대사 몰입 (`tight close-up on the character's face`) |
| 23 | **익스트림 클로즈업** | `Extreme close-up` (`ECU`) | 눈동자, 입술, 방아쇠를 당기는 손가락 등 특정 부위만 극단적으로 확대 | 극도의 긴장감, 결의, 결정적 단서 강조 (`extreme close-up on trembling eyes`) |
| 24 | **하이 앵글** | `High angle` | 눈높이보다 위에서 인물을 내려다봄 | 피사체가 작고 약해 보이거나 위기에 몰린 느낌 (`high-angle shot looking down at the character`) |
| 25 | **로우 앵글** | `Low angle` | 눈높이보다 아래에서 인물을 올려다봄 | 피사체가 크고 당당하며 위압감 넘쳐 보임 (`dramatic low-angle hero shot looking up`) |
| 26 | **버즈아이** | `Bird's-eye` (`Overhead / Top-down`) | 머리 바로 위 수직(90도)에서 바닥을 내려다봄 | 공간 배치와 이동 동선을 기하학적으로 보여줌 (`direct overhead bird's-eye view`) |
| 27 | **더치 앵글** | `Dutch angle` (`Canted angle`) | 카메라 수평을 일부러 기울여 대각선 구도를 만듦 | 심리적 불안, 광기, 균형이 깨진 긴장 상태 (`tilted Dutch angle framing`) |

### 3-4. 구도, 렌즈, 초점 (28~36) - 무엇을 담고 어디에 초점을 두나

- 비교 영상: [camerawork-4-composition-lens-focus.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-4-composition-lens-focus.mp4)
- 3x3 비교 시트:
![구도와 렌즈, 초점 28~36 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-4-composition-lens-focus.jpg)

| 번호 | 한글명 | 영문 키워드 | 광학/구도 특성 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 28 | **어깨 너머 샷** | `Over-the-shoulder` (`OTS`) | 앞사람의 어깨와 뒷머리를 걸치고 맞은편 인물을 촬영 | 두 인물의 시선 방향과 대화 거리감 형성 (`over-the-shoulder shot looking at the opponent`) |
| 29 | **투 샷** | `Two shot` | 두 인물을 한 화면 안에 나란히 담음 | 두 캐릭터의 관계, 대조적인 반응 동시 포착 (`medium two-shot of both characters`) |
| 30 | **광각 렌즈** | `Wide lens 12mm` (`14mm~24mm`) | 화각이 넓고 피사체에 가까이 다가갈수록 원근감이 과장됨 | 주먹이나 무기가 카메라 앞으로 거대하게 뻗어 나오는 박력 있는 액션 (`12mm ultra-wide lens close to subject, exaggerated perspective`) |
| 31 | **망원 렌즈** | `Telephoto lens 85mm` (`85mm~200mm`) | 멀리서 당겨 찍어 앞뒤 공간이 납작하게 압축됨 | 인물 비율이 단정하고 배경이 밀도 있게 달라붙는 영화적 초상 (`85mm telephoto lens, compressed background`) |
| 32 | **얕은 심도** | `Shallow focus` (`Shallow DOF / Bokeh`) | 피사체만 또렷하고 앞뒤 배경은 부드럽게 흐려짐 | 복잡한 배경에서 주인공 얼굴과 표정에만 시선 집중 (`shallow depth of field, creamy blurred bokeh background`) |
| 33 | **딥 포커스** | `Deep focus` | 가까운 전경부터 먼 배경까지 모두 선명하게 초점이 맞음 | 전경의 인물과 배경에서 동시에 벌어지는 사건을 다 보여줌 (`deep focus keeping foreground and background crisp`) |
| 34 | **랙 포커스** | `Rack focus` (`Focus pull`) | 한 컷 안에서 초점을 앞 인물에서 뒤 인물(또는 그 반대)로 옮김 | 관객의 주의를 자연스럽게 다른 대상에게 이동 (`rack focus shifting from foreground character to background figure`) |
| 35 | **리빌** | `Reveal` (`Foreground wipe reveal`) | 벽이나 가림막 뒤에 숨어 있던 카메라가 옆으로 나오며 대상을 드러냄 | 새로운 공간이나 등장인물의 극적인 첫 등장 (`camera trucks out from behind a pillar to reveal the scene`) |
| 36 | **3분할 구도** | `Rule of thirds` | 화면을 가로세로 3등분한 교차선 위에 인물을 배치하고 시선 쪽 여백을 둠 | 중앙 배치보다 안정적이면서 이야기가 흐르는 영화적 여백 (`composed on rule of thirds with leading room`) |

### 3-5. 장면 전환 (37~45, 51~54) - 장면과 장면을 잇는 법

- 비교 영상: [camerawork-5-transitions.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-5-transitions.mp4)
- 3x3 비교 시트:
![장면 전환 37~45 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-5-transitions.jpg)

| 번호 | 한글명 | 영문 키워드 | 전환 메커니즘 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 37 | **하드 컷** | `Hard cut` (`Straight cut`) | 별도 효과 없이 즉시 다음 장면으로 바뀜 | 가장 기본적이고 깔끔한 컷 전환 (`clean hard cut to next angle`) |
| 38 | **매치 컷** | `Match on action` (`Match cut`) | 앞 장면의 동작(손 흔들기, 펀치, 발걸음) 궤적이 다른 배경/앵글의 다음 장면 동작으로 끊김 없이 이어짐. 동작 대신 모양을 맞추기도 함(둥근 머리가 다음 장면의 해로 이어지는 `graphic match cut`) | 시간과 장소가 바뀌어도 리듬이 끊기지 않는 세련된 연결 (`match on action cut as she waves her hand into a new scene`) |
| 39 | **점프 컷** | `Jump cut` | 같은 카메라 구도에서 시간만 건너뛰며 인물의 위치나 포즈가 툭툭 바뀜 | 빠른 시간 경과, 초조함, 뮤직비디오 스타일의 리듬감 (`rhythmic jump cuts in the same framing`) |
| 40 | **휩 팬 전환** | `Whip transition` (`Whip pan cut`) | 카메라를 빠르게 휙 돌리는 블러 끝에 다음 장면이 이어짐 | 두 장면을 한 호흡의 빠른 이동처럼 연결 (`whip pan transition into the next location`) |
| 41 | **줌 블러 전환** | `Zoom blur` (`Crash zoom transition`) | 화면 중앙으로 빨려 들어가듯 급격히 줌 인하며 블러 너머로 다음 장면 등장 | 강렬한 속도감, 시공간 도약 (`rapid zoom blur transition pulling into the next shot`) |
| 42 | **플래시** | `Flash` (`Flash cut`) | 카메라 플래시가 터지거나 번개가 치듯 화면이 하얗게 번쩍이며 바뀜 | 타격 임팩트, 사진 촬영, 기억 회상 전환 (`bright white flash transition on impact`) |
| 43 | **디졸브** | `Dissolve` (`Cross dissolve`) | 앞 장면이 서서히 옅어지며 뒷장면과 겹쳐서 바뀜 | 서정적인 시간의 흐름, 감정의 여운과 회상 (`gradual cross dissolve into the next scene`) |
| 44 | **원테이크** | `One take` (`Continuous long take`) | 컷 분할 없이 카메라가 인물을 따라 이동하며 한 번에 이어 찍음 | 끊기지 않는 현장감과 압도적 몰입 (`seamless continuous one-take shot following the action`) |
| 45 | **페이드** | `Fade` (`Fade to black / Fade in`) | 화면이 완전히 어두워졌다가(암전) 다시 밝아지며 새 장면 시작 | 챕터의 끝과 새로운 막의 시작 (`fade to black then fade in on the new scene`) |
| 51 | **와이프** | `Wipe` | 경계선이 화면을 가로질러 지나가며 그 뒤로 다음 장면이 드러남 | 장소나 시간을 분명하게 넘기는 장 전환 (`horizontal wipe transition revealing the next scene`) |
| 52 | **스매시 컷** | `Smash cut` | 조용한 장면에서 예고 없이 소란스럽거나 정반대인 장면으로 끊음 | 충격, 코미디의 반전, 꿈에서 깨는 순간 (`smash cut from the silent sleeping scene to a loud chaotic street`) |
| 53 | **J컷** | `J-cut` | 다음 장면의 소리가 화면보다 먼저 들어옴 | 다음 장면 예고, 대화의 자연스러운 넘김 (`audio of the next scene starts before the picture cuts`) |
| 54 | **L컷** | `L-cut` | 앞 장면의 소리가 다음 장면의 화면 위로 이어짐 | 감정의 여운, 말이 끝나기 전에 넘어가는 반응 컷 (`audio of the previous scene continues over the next shot`) |

- 51~54는 3x3 비교 영상에 없다. 시연은 3-7절의 showheyohtaki 3/3편으로 본다.
- 53과 54는 소리 편집이다. Seedance는 클립마다 소리를 따로 만들므로(`generate_audio`), 클립을 이어 붙이는 편집 단계에서 다음 클립의 오디오를 화면 컷보다 앞당기거나(J컷) 앞 클립의 오디오를 뒤로 늘인다(L컷). 52 스매시 컷은 한 클립 안의 타임블록으로 지시해도 되고, 따로 만든 두 클립을 편집에서 이어도 된다.

### 3-6. 시간 연출 (47~50) - 재생 속도로 만드는 연출

카메라 궤적이 아니라 화면 속 시간이 흐르는 빠르기를 바꾸는 기법이다. 1-4절 5가지 디테일의 가속 곡선은 48 스피드 램프를 카메라 이동에 건 경우다. 시연은 3-7절의 showheyohtaki 2/3편으로 본다.

| 번호 | 한글명 | 영문 키워드 | 시간 처리 원리 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 47 | **슬로 모션** | `Slow motion` (`High frame rate`) | 고속으로 찍은 장면을 느리게 재생해 동작을 늘림(예: 120fps를 0.25배속) | 결정적 순간 강조, 흩날리는 입자와 머리카락의 디테일 (`slow motion at 120fps, petals drifting as she turns`) |
| 48 | **스피드 램프** | `Speed ramp` | 한 컷 안에서 재생 속도를 빠름에서 느림으로(또는 그 반대로) 바꿈 | 타격 직전 급감속, 액션의 리듬 (`speed ramp: fast approach, dropping into slow motion at the moment of impact`) |
| 49 | **타임랩스** | `Time-lapse` | 고정 구도로 긴 시간을 빠르게 감아 보여 줌 | 시간 경과, 구름과 인파와 해의 이동 (`time-lapse from noon to dusk, crowds streaming past, clouds racing overhead`) |
| 50 | **프리즈 프레임** | `Freeze frame` | 움직임을 한 프레임에서 멈춰 정지 화면으로 붙잡음 | 결정적 순간, 인물 소개, 컷의 마무리 (`freeze frame at the peak of the jump`) |

- 47과 49는 프롬프트로 지시한다. 48과 50도 프롬프트로 지시할 수 있지만, 바뀌는 시점과 길이를 정확히 맞춰야 하면 생성한 클립에 후반에서 건다(ffmpeg `setpts`로 구간 속도를 바꾸고, `tpad=stop_mode=clone`으로 마지막 프레임을 늘인다).

### 3-7. showheyohtaki 치트시트 24와 일본어 명칭 대조

`@showheyohtaki`의 X 포스트(「AIへの指示用に、"動画のカメラワークと切り替えの名前" をまとめました！」, [원문](https://x.com/showheyohtaki/status/2109112248832503895))는 Claude나 Codex로 영상을 만들 때 「분위기 있게」 대신 기법 이름으로 지시하라는 취지로 24가지 기법을 비교 영상 3편(편마다 8칸)과 치트시트 1장에 정리했다. 칸마다 오른쪽 위 표시(각도, 초점 거리, 속도, `120fps ×0.25`, `A → B`)가 그 기법이 조절하는 값을 보여 주고, J컷과 L컷 칸은 영상과 소리 트랙의 타임라인 도식으로 차이를 보여 준다(원본 영상에 소리는 없다). 원문이 지워져도 볼 수 있도록 R2에 보관했다.

![카메라워크와 전환 치트시트 24](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/cheatsheet-24.jpg)

- 1/3 카메라의 움직임 (시트 01~08): [영상](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/video-1-camera-moves.mp4) / [첫 화면](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/still-1-camera-moves.jpg) / [접촉판](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/contact-1-camera-moves.jpg)
- 2/3 촬영 방법과 시간 연출 (시트 09~16): [영상](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/video-2-shooting-and-time.mp4) / [첫 화면](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/still-2-shooting-and-time.jpg) / [접촉판](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/contact-2-shooting-and-time.jpg)
- 3/3 화면 전환 (시트 17~24): [영상](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/video-3-transitions.mp4) / [첫 화면](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/still-3-transitions.jpg) / [접촉판](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/showheyohtaki-camerawork/contact-3-transitions.jpg)

시트 번호와 이 카탈로그 번호는 다르다. 일본어 자료나 영상을 볼 때 아래 표로 옮겨 읽는다.

| 시트 | 일본어 | 영문 | 이 카탈로그 |
|---|---|---|---|
| 01 | パン | Pan | 01 |
| 02 | ティルト | Tilt | 02 |
| 03 | ドリーイン | Dolly in | 03 |
| 04 | ズームイン | Zoom in | 10 |
| 05 | トラッキング | Tracking shot | 12 |
| 06 | オービット | Orbit (Arc shot) | 08 |
| 07 | クレーンアップ | Crane up | 07 |
| 08 | ドリーズーム | Dolly zoom (Vertigo) | 11 |
| 09 | ラックフォーカス | Rack focus | 34 |
| 10 | 手持ち風 | Handheld | 16 |
| 11 | FPV | FPV drone shot | 46 |
| 12 | ダッチアングル | Dutch angle | 27 |
| 13 | スローモーション | Slow motion | 47 |
| 14 | スピードランプ | Speed ramp | 48 |
| 15 | タイムラプス | Time-lapse | 49 |
| 16 | フリーズフレーム | Freeze frame | 50 |
| 17 | ジャンプカット | Jump cut | 39 |
| 18 | マッチカット | Match cut | 38 |
| 19 | ホイップパン | Whip pan | 40 (카메라 동작으로는 15) |
| 20 | クロスディゾルブ | Cross dissolve | 43 |
| 21 | ワイプ | Wipe | 51 |
| 22 | スマッシュカット | Smash cut | 52 |
| 23 | Jカット | J-cut | 53 |
| 24 | Lカット | L-cut | 54 |

## 4. 5단 카메라 프롬프트 공식 (`Camera / Movement / Speed / Framing / End`)

Seedance 프롬프트에서 카메라워크를 문장으로 조립할 때는 아래 5단 순서를 따른다(`AI Camera Movements` 정본 결합).

```text
[1. Camera 시작 위치/앵글/렌즈] + [2. Movement 이동 기법(01~18)과 축 회전(Yaw/Pitch/Roll)] + [3. Speed 속도 곡선과 흔들림/블러] + [4. Framing 샷 크기/심도/초점(19~36)] + [5. End 도착 구도 또는 전환(37~45)]
```

### 조합 규칙

- **한 타임블록에는 주 이동 1개 + 보조 수식 1개만 쓴다**: 한 구간에 `dolly out` + `360 orbit` + `crane up`처럼 3개 이상의 상충하는 큰 이동을 동시에 넣으면 모델이 방향을 잃는다.
- **피사체 동작과 카메라 동작을 분리해 적는다**: 인물이 무엇을 하는지(예비 동작 -> 본 동작 -> 반동)와 카메라가 어떻게 움직이는지를 한 문장 안에서 명확히 구분한다.
- **기법 이름에 걸리는 시간, 속도, 대상을 붙인다**: showheyohtaki 치트시트의 맺음말대로 이름만 적지 말고 `over 3 seconds`, `slowly`, `toward the character`를 붙인다(예: `slow dolly in toward the character over 3 seconds`). 5단 공식의 Speed와 End 칸이 이 값을 받는다.

### 실전 프롬프트 예시

- **광각 원테이크 액션 (스토리보드 + 오비트 + 트래킹)**:
  > `Continuous one-take shot with a 12mm wide lens. Starting in a low-angle two-shot of the thief and Lily, the camera orbits 180 degrees around them, then tracks closely along the thief's extended hand with directional motion blur and whip-fast speed ramp, settling right in front of the thief's face in a shallow-focus close-up.`
- **정밀 앵글 + 랙 포커스 대화 샷**:
  > `Over-the-shoulder shot with an 85mm telephoto lens, camera yaw +10 degrees and pitch -15 degrees. Starts with shallow focus on the foreground speaker, then smooth rack focus pulls to Lily in the background as she turns her head directly toward the lens.`

### 코드로 그리는 영상 (Remotion, HTML 애니메이션)

- showheyohtaki의 비교 영상 3편이 이 방식의 예다. 3D 장면에서 카메라의 위치, 회전, 화각(FOV)을 시간축으로 보간하면 01~18과 46의 카메라 움직임 대부분이 되고, 재생 속도를 보간하면 47~50의 시간 연출이 된다. 조절하는 값을 칸 구석에 띄우면 그대로 시연 영상이 된다.
- Remotion이면 전환은 `@remotion/transitions`의 `fade()`(43 디졸브)와 `wipe()`(51 와이프), 정지는 `<Freeze>`(50), 속도는 영상의 `playbackRate`(47~49)로 만든다. J컷과 L컷(53, 54)은 오디오 `<Sequence>`의 `from`을 화면 시퀀스보다 앞당기거나 늦춘다.

