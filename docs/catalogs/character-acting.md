---
axis:
- subject.expression
- subject.head-angle
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
  - edit
sample_cues:
- AU0 Neutral
- AU6+12 Duchenne Smile
- R12+14 Smirk
- AU1+4 Worried Brows
- 60° Steep 3/4
- Over-Shoulder Look
- Head Roll (Tilt)
title: character-acting
description: '인물 표정(FACS Action Units 조합 12종, 영상 연기 비트용 단일 AU와 강도 표기)과 고개 회전 및 상하
  기울기 각도(12종)를 정의하는 범용 인물 연기 카탈로그. 특정 캐릭터에 종속되지 않으며 모든 인물 이미지와 영상 생성 프롬프트에 조합한다.

  '
tags:
- catalog-entry
- character-acting
- catalog-body
source_path: catalogs/character-acting
id: pub_c0fbf01816d3
category: catalog
subcategory: common
updated_at: '2026-11-23T09:03:48.434Z'
---

# character-acting (인물 표정 FACS 12종, 영상 연기용 단일 AU, 고개 각도 12종 카탈로그)

인물이 등장하는 이미지와 영상 프롬프트에서 막연한 감정 형용사(`smiling`, `sad`, `dynamic angle`) 대신 해부학적 안면 근육 기호(FACS Action Units)와 고개 회전 및 상하 기울기 각도를 명시할 때 사용하는 범용 인물 연기 카탈로그다. 특정 캐릭터에 종속되지 않으며 서소영, 사이키델릭 메이드 등 모든 인물에 공통으로 쓴다.

## 1. FACS 표정 12선 (`axis: subject.expression`)

| 항목 ID | 코드 | 영문 캡션 | 한국어 의미 | 프롬프트 표기 (`cues`) |
|---|---|---|---|---|
| `#au0` | `AU0` | `AU0 Neutral` | 기준 무표정 | `relaxed face, no muscle action, calm resting gaze` |
| `#au12` | `AU12` | `AU12 Lip Corner Puller` | 온화한 미소 | `gentle closed-mouth social smile, eyes unchanged` |
| `#au6-12` | `AU6+12` | `AU6+12 Duchenne Smile` | 환한 웃음 | `genuine smile, cheeks raised, eyes narrowed into crescents` |
| `#r12-14` | `R12+14` | `R12+14 Smirk` | 한쪽 입꼬리 미소 | `asymmetric knowing smirk, only one lip corner pulled up with a small dimple` |
| `#au1-2` | `AU1+2` | `AU1+2 Brow Raiser` | 놀람, 경계심 | `inner and outer brows raised, eyes widened, mouth closed` |
| `#au27` | `AU27` | `AU27 Mouth Stretch` | 경악, 감탄 | `jaw dropped, mouth wide open in a vertical oval, brows raised` |
| `#au4` | `AU4` | `AU4 Brow Lowerer` | 찌푸림, 의심 | `brows pulled down and together, vertical furrow between the brows` |
| `#au1-4` | `AU1+4` | `AU1+4 Worried Brows` | 걱정, 곤란 | `inner brow corners raised while drawn together, oblique worried brows` |
| `#au15` | `AU15` | `AU15 Lip Corner Depressor` | 쓸쓸함, 슬픔 | `lip corners pulled down into a downward curve, gaze lowered` |
| `#au23-24` | `AU23+24` | `AU23+24 Lip Press` | 결의, 인내 | `lips pressed firmly together and thinned, steady eyes` |
| `#au43` | `AU43` | `AU43 Eyes Closed` | 평온, 사색 | `both eyes gently closed, relaxed brows` |
| `#au46` | `AU46` | `AU46 Wink` | 장난기 | `one eye closed in a playful wink, slight smile` |

### 표정 지정 원칙
1. 장면의 감정에 맞는 항목을 고른다. 표에 없는 복합 감정은 가까운 AU 조합으로 적는다(예: 두려움 `AU1+2+4+5+20`, 혐오 `AU9+10`, 경멸 `R14`).
2. 프롬프트에는 AU 코드와 근육 동작(`cues`)을 함께 적는다. 감정 형용사만 쓰면 생성 모델이 무난한 미소나 무표정으로 회귀한다.
3. 선택한 인물 정본(`subject.identity`)에 해당 AU의 레퍼런스 시트 오버레이(`bindings`)가 등록되어 있으면 그 시트 이미지를 보조 입력으로 함께 넣는다.
4. 영상에서 표정이 시간에 따라 바뀌는 연기 장면은 이 표를 비트의 시작 상태와 종료 상태로 쓰고, 그 사이의 변화는 자연어 동작 묘사를 먼저 쓴 뒤 AU 코드와 강도를 문단 끝의 보조 교정 줄로 붙인다(3절).

## 2. 고개 회전과 기울기 12선 (`axis: subject.head-angle`)

카메라와 인물의 거리 및 화면 구도는 `camera-framing`(`camera.shot-size`, `camera.angle`)이 정하고, 이 표는 피사체 자신의 고개가 몸통이나 카메라에 대해 어느 각도로 돌고 기울어지는지를 정한다.

| 항목 ID | 영문 캡션 | 한국어 의미 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `#front-0` | `0° Front` | 정면 | `0-degree dead-center front view, eyes looking straight at the camera` |
| `#left-30` | `30° 3/4 Left` | 얕은 반측면, 좌 | `head turned 30 degrees to the viewer's left, both eyes clearly visible` |
| `#right-45` | `45° 3/4 Right` | 반측면, 우 | `head turned 45 degrees to the viewer's right, classic three-quarter portrait angle` |
| `#profile-90` | `90° Profile` | 정측면 | `exact 90-degree side profile facing the viewer's left, clean nose bridge and jawline silhouette` |
| `#steep-60` | `60° Steep 3/4` | 깊은 반측면 | `head turned 60 degrees to the viewer's left, far eye partially foreshortened by nose bridge` |
| `#back-135` | `135° 3/4 Back` | 후측면 | `head turned 135 degrees away from the camera, showing back of head, ear, and cheek contour` |
| `#chin-up` | `High Tilt (Chin Up)` | 고개 들기 | `facing front with chin raised 25 degrees upward, looking slightly down at the camera` |
| `#chin-down` | `Low Tilt (Chin Down)` | 고개 숙이기 | `facing front with chin tucked 25 degrees downward, looking up through eyelashes` |
| `#three-quarter-up` | `3/4 High Tilt` | 반측면 고개 들기 | `head turned 40 degrees left and tilted upward` |
| `#three-quarter-down` | `3/4 Low Tilt` | 반측면 고개 숙이기 | `head turned 40 degrees left and tilted downward in a contemplative angle` |
| `#head-roll` | `Head Roll (Tilt)` | 고개 갸웃하기 | `facing front with head tilted 18 degrees sideways toward one shoulder` |
| `#over-shoulder-look` | `Over-Shoulder Look` | 어깨 너머 돌아보기 | `shoulders angled away from camera while head turns back over shoulder to look at the viewer` |

## 3. 영상 연기용 단일 AU와 강도

영상에서 표정을 시간에 따라 옮길 때 자연어 동작 묘사 뒤에 보조 교정으로 붙이는 단일 근육 단위다. 1절의 조합 표정이 한 순간의 상태라면, 이 표는 그 상태를 이루는 근육을 비트마다 하나씩 올리고 내릴 때 쓴다. AU4, AU15, AU43 단일 동작은 1절 표(`#au4`, `#au15`, `#au43`)를 그대로 쓴다. 출처는 Foyege의 Seedance 2.5 연기 단편 해설(2026)이다.

| 코드 | 근육 동작 | 연기에서 주로 읽히는 것 | 프롬프트 표기 (`cues`) |
|---|---|---|---|
| `AU1` | Inner Brow Raiser | 호소, 슬픔, 억울함 | `inner brow corners lift, faint arched creases at the center of the forehead` |
| `AU5` | Upper Lid Raiser | 충격, 경계, 격앙된 추궁 | `upper eyelids raised, eyes widened` |
| `AU7` | Lid Tightener | 억누른 분노, 고인 눈물 | `lower eyelids tightened, gaze sharpened and fixed` |
| `AU9` | Nose Wrinkler | 혐오, 격한 맞받아침 | `nose wrinkled, nostrils pulled upward` |
| `AU10` | Upper Lip Raiser | 경멸, 이를 드러낸 반격 | `upper lip raised, upper teeth bared` |
| `AU17` | Chin Raiser | 울음 참기 | `chin pushed up, lower lip pressed upward, dimpled chin` |
| `AU20` | Lip Stretcher | 두려움, 이 사이로 말을 짜냄 | `lip corners stretched sideways, lips tense` |
| `AU23` | Lip Tightener | 감정 억제 | `lips tightened and narrowed, holding the feeling in` |
| `AU25+26` | Lips Part, Jaw Drop | 억누르던 감정이 짧게 터짐 | `lips part and the jaw drops briefly` |

강도는 코드 뒤에 붙인다. A는 Trace(겨우 보임), B는 Slight(약함), C는 Marked(뚜렷함), D는 Severe(강함), E는 Maximum(극한)이다. 예: `AU1-C, AU15-B, AU17-C`. 첫 비트부터 D나 E로 올리면 뒤에서 더 고조될 여유가 없으니 낮은 단계에서 시작한다.

