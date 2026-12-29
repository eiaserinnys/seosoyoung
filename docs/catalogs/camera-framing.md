---
axis:
- camera.shot-size
- camera.angle
- camera.lens
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
  - edit
sample_cues:
- Extreme Close-Up (ECU)
- Medium Close-Up (MCU)
- Cowboy Shot
- Over-the-Shoulder Shot (OTS)
- Low Angle Shot / High Angle Shot / Dutch Angle
- Wide lens 12mm / Telephoto lens 85mm / Shallow focus / Rule of thirds
title: camera-framing
description: '이미지와 영상 장면의 구도를 정하는 카메라 샷 크기(01~07), 복수 인물 배치(08~13), 카메라 앵글과 시점(14~20),
  기초 연출(21~25), 렌즈 화각과 피사계 심도 및 3분할 구도(26~32) 카탈로그. 프롬프트 구문과 샷별 선화 구도 레퍼런스 이미지를 제공한다.

  '
tags:
- catalog-entry
- camera-framing
- camera-shot-reference
- skill-body
source_path: catalogs/camera-framing
id: pub_d9c4763c91ea
category: catalog
subcategory: common
updated_at: '2026-10-25T12:14:22.825Z'
---

# camera-framing (카메라 샷, 앵글, 렌즈, 구도 32선 카탈로그)

이미지와 장면의 구도를 카메라 샷 25가지 용어(거리와 프레이밍, 여러 인물 배치, 앵글과 시점, 기초 연출)로 정해 프롬프트에 적고, 필요하면 선화 구도 이미지를 구도 참조로 넣는다. 용어와 정의는 Adobe 「Camera shots and angles」(https://www.adobe.com/creativecloud/video/production/cinematography/camera-shots-and-angles.html)를 따랐다. 그림은 서소영 선화 정본(한복 프로필과 3면도)을 시드로 gpt-image-2.5-flare가 그린 스토리보드 선화다(261022, 카드 #591).

## 쓰는 곳과 쓰지 않는 곳

- 쓴다: 이미지 생성 프롬프트(`gpt-image-gen`, `gallery-post`, 미드저니, 아티클 삽화, 캐릭터 썸네일과 표지)의 구도를 정할 때. 연작 삽화나 스토리보드에서 컷마다 구도를 나눠 배정할 때. 영상 콘티의 컷을 설계할 때.
- 선화 구도 이미지를 입력으로 넣는 것은 서소영을 그릴 때 가장 잘 맞는다(그림 속 인물이 서소영이다). 다른 인물에 넣을 때는 구도만 참조하라는 지시를 붙이고, 결과의 얼굴과 머리가 서소영 쪽으로 끌리지 않았는지 본다. 끌리면 이미지를 빼고 용어만 쓴다.
- 정본 화풍 참조가 따로 있는 스킬(`generate-chibi-seosoyoung`, `psychedelic-maid`)에는 선화 구도 이미지를 넣지 않는다. 용어는 쓴다.
- 외부 프롬프트를 원문대로 옮기는 `gallery-post` scrapped 모드에서는 원문의 구도 지시를 바꾸지 않는다.
- 표정은 `seosoyoung-canon`의 FACS 표, 색과 빛은 `color-palette`와 `lighting-reference`가 정한다. 넷을 함께 쓰는 순서는 `gpt-image-gen` 「인물의 표정과 구도 지정」이 정본이다.

## 원본 자료

- 샷별 선화: `$AGENT_COMMON_FILES_DIR/skills/camera-shot-reference/references/shots/{번호}-{slug}.png` (1536x1024, 16계조 회색 PNG)
- 갈래별 일람: `references/sheets/distance.png`, `multiple.png`, `angle.png`, `foundational.png`, 전체 일람 `references/sheets/all-25.png`
- 이름과 생성 지시: `references/shots.json`
- R2: `https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/camera-shots/shots/{번호}-{slug}.png`, 일람은 같은 경로의 `sheets/`

![카메라 샷과 앵글 25선 선화 구도](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/camera-shots/sheets/all-25.png)

## 네 갈래

- 거리와 프레이밍(01~09): `ECU`, `CU`, `MCU`, `MS`, `Cowboy`, `MLS`, `LS`, `FS`, `WS`
- 여러 인물(10~12): `Over-the-shoulder`, `Two-shot`, `Three-shot`
- 앵글과 시점(13~20): `Eye-level`, `High angle`, `Low angle`, `Dutch angle`, `Bird's-eye view`, `POV`, `Reverse shot`, `Profile shot`
- 기초 연출(21~25): `Master shot`, `Establishing shot`, `Insert shot`, `Cutaway shot`, `Reaction shot`

## 25선 일람표

| 번호 | 영어 프롬프트 표기 | 한국어 명칭 | 화면이 담는 것과 쓰임 | 파일 |
|---|---|---|---|---|
| 01 | `Extreme close-up (ECU)` | 익스트림 클로즈업 | 눈, 입술, 소품 같은 작은 부분만 화면을 채운다. 대사로 드러나지 않는 감정과 긴장을 키운다 | `01-extreme-close-up.png` |
| 02 | `Close-up (CU)` | 클로즈업 | 얼굴 하나가 화면을 채운다. 미세한 표정이나 중요한 물건을 보여 준다. FACS 표정을 보여 줄 기본 샷 | `02-close-up.png` |
| 03 | `Medium close-up (MCU)` | 미디엄 클로즈업 | 가슴 위. 표정과 약간의 몸짓을 함께 담아 감정이 큰 순간에 쓴다 | `03-medium-close-up.png` |
| 04 | `Medium shot (MS)` | 미디엄 샷 | 허리 위. 인물과 배경이 균형을 이루는 대화와 일상 장면의 기본 | `04-medium-shot.png` |
| 05 | `Cowboy shot` | 카우보이 샷 | 허벅지 중간 위. 얼굴을 보이면서 손과 몸짓, 배경을 함께 담는다 | `05-cowboy-shot.png` |
| 06 | `Medium long shot (MLS)` | 미디엄 롱 샷 | 무릎 위. 움직임과 디테일의 균형. 서서 나누는 대화, 걷는 인물 | `06-medium-long-shot.png` |
| 07 | `Long shot (LS)` | 롱 샷 | 전신이 작게 보이고 주변 공간이 넓다. 규모, 거리, 고립감 | `07-long-shot.png` |
| 08 | `Full shot (FS)` | 풀 샷 | 머리부터 발끝까지 화면 높이를 거의 채운다. 의상과 자세 전체가 중요할 때 | `08-full-shot.png` |
| 09 | `Wide shot (WS)` | 와이드 샷 | 광각으로 넓은 공간을 담고 인물은 작다. 장소와 인물의 관계를 세운다 | `09-wide-shot.png` |
| 10 | `Over-the-shoulder shot (OTS)` | 오버 더 숄더 샷 | 앞사람의 뒤통수와 어깨 너머로 마주한 상대를 본다. 대화의 흐름, 힘과 긴장의 변화 | `10-over-the-shoulder.png` |
| 11 | `Two-shot` | 투 샷 | 두 사람을 한 화면에. 관계, 거리, 상호작용 | `11-two-shot.png` |
| 12 | `Three-shot` | 쓰리 샷 | 세 사람을 한 화면에, 흔히 삼각 배치. 결속, 불균형, 갈등 | `12-three-shot.png` |
| 13 | `Eye-level shot` | 아이 레벨 샷 | 카메라가 눈높이. 힘의 우열을 싣지 않는 중립적 시선 | `13-eye-level.png` |
| 14 | `High angle shot` | 하이 앵글 샷 | 위에서 내려다본다. 인물이 작고 약하거나 갇혀 보인다 | `14-high-angle.png` |
| 15 | `Low angle shot` | 로우 앵글 샷 | 아래에서 올려다본다. 인물이 크고 강하며 위압적으로 보인다 | `15-low-angle.png` |
| 16 | `Dutch angle` | 더치 앵글 | 카메라를 옆으로 기울여 수평이 무너진다. 불안, 불안정, 어긋남 | `16-dutch-angle.png` |
| 17 | `Bird's-eye view` (`overhead shot`) | 버즈 아이 뷰 | 바로 위에서 수직으로 내려다본다. 작음, 고립, 공간의 배치와 규모 | `17-birds-eye-view.png` |
| 18 | `Point-of-view shot (POV)` | 시점 샷 | 인물의 눈으로 본 화면. 자기 손과 소매만 화면 아래에 보인다. 관객을 인물 안으로 들인다 | `18-point-of-view.png` |
| 19 | `Reverse shot` | 리버스 샷 | 오버 더 숄더의 반대편. 대화 상대 쪽으로 돌아 공간의 연속을 지킨다 | `19-reverse-shot.png` |
| 20 | `Profile shot` | 프로필 샷 | 정측면. 사색, 거리감, 감정의 물러섬 | `20-profile-shot.png` |
| 21 | `Master shot` | 마스터 샷 | 장면 전체를 한 번에 담는 넓은 고정 화면. 이후 가까운 샷들의 기준 | `21-master-shot.png` |
| 22 | `Establishing shot` | 설정 샷 | 장면 첫머리의 아주 넓은 바깥 풍경. 장소, 시간, 분위기를 알린다 | `22-establishing-shot.png` |
| 23 | `Cut-in / insert shot` | 인서트 샷 | 손이나 물건 같은 작은 단서를 가까이 보여 준다. 이야기가 기대는 디테일로 시선을 끈다 | `23-insert-shot.png` |
| 24 | `Cutaway shot` | 컷어웨이 샷 | 주된 행동 밖의 사물이나 사건을 잠깐 보여 준다. 맥락과 긴장을 더한다 | `24-cutaway-shot.png` |
| 25 | `Reaction shot` | 리액션 샷 | 화면 밖 무언가에 반응하는 인물의 클로즈업. 시선이 화면 밖을 향한다 | `25-reaction-shot.png` |

## 그리지 않은 카메라 이동 (영상용)

Adobe 글의 이동 샷과 롱테이크는 정지 그림으로 옮길 수 없어 그리지 않았다. 영상 콘티와 영상 생성 프롬프트에 용어로만 쓴다.

| 영어 표기 | 한국어 명칭 | 움직임과 쓰임 |
|---|---|---|
| `Tracking shot` | 트래킹 샷 | 카메라가 인물을 따라 움직인다. 추진력과 몰입 |
| `Pan shot` | 팬 샷 | 제자리에서 수평으로 돌며 공간이나 정보를 드러낸다 |
| `Dolly in`, `Dolly out`, `Dolly zoom` | 돌리 인, 돌리 아웃, 돌리 줌 | 카메라가 다가가 긴장을 높이거나 물러나 고립을 드러낸다. 돌리 줌은 반대 방향 줌을 함께 걸어 현기증을 만든다 |
| `Push-in`, `Push-out` | 푸시 인, 푸시 아웃 | 천천히 다가가 초점을 모으거나 물러나 고립을 강조한다 |
| `Sequence shot` | 시퀀스 샷 | 컷 없이 이어지는 롱테이크. 순간을 실시간으로 겪게 한다 |

## 프롬프트에 적는 법

1. 주제와 화풍, 표정을 정한 뒤 샷을 고른다. 거리(01~09) 하나와 앵글(13~20) 하나를 조합할 수 있다. 예: `Medium close-up, low angle`.
2. 영어 표기와 함께 화면 가장자리가 어디를 자르는지 한 문장으로 적는다. 용어만 쓰면 모델이 한 단계 넓게 잡는 일이 잦다. 이 일람을 만들 때도 ECU가 두 번 클로즈업에 가깝게 나왔고, 「위 가장자리는 눈썹 바로 위, 아래 가장자리는 콧등을 자른다」고 적고 배경 지시를 빼서야 맞았다.
3. 구도를 더 정확히 맞춰야 하면 해당 샷의 선화를 마지막 입력 이미지로 넣고 이렇게 적는다: `Image N is a line-art camera composition guide; copy only its camera angle, framing and figure placement. Do not copy its line-art style, setting or other details.`
4. 연작 삽화와 표지 후보는 컷마다 다른 샷을 배정해 같은 구도가 되풀이되지 않게 한다.

```text
Composition: Low angle shot, the camera near the ground looking up at her standing tall, she fills the frame from feet to head with strong upward perspective.
```

261022 시험에서 서소영 정본 시드, 표정 시트와 함께 `15-low-angle.png`, `10-over-the-shoulder.png`를 넣은 두 조합 모두 구도가 그대로 옮겨졌다. 예시 이미지와 프롬프트는 `seosoyoung-canon` 「함께 쓴 예」에 있다.


## 5. 렌즈 화각, 피사계 심도, 영화적 구도 보강 (26~32, 충무로마피아 45선 통합)

정지 이미지와 영상 첫 프레임에서 샷 크기(01~13) 및 카메라 앵글(14~20)과 직교로 조합하는 광학 렌즈(`camera.lens`), 초점 심도, 구도 법칙 7가지다.

- 비교 영상: [camerawork-4-composition-lens-focus.mp4](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/camerawork-4-composition-lens-focus.mp4)
- 3x3 비교 시트: ![구도와 렌즈, 초점 비교 그리드](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/seedance-camerawork/grid-4-composition-lens-focus.jpg)

| 번호 | 한국어 | 영어 (`cues`) | 광학 및 구도 특성 | 연출 효과와 프롬프트 구문 |
|---|---|---|---|---|
| 26 | 광각 렌즈 | `Wide lens 12mm` (`14mm-24mm`) | 화각이 넓고 피사체에 가까이 다가갈수록 원근감이 과장됨 | 주먹이나 무기가 카메라 앞으로 거대하게 뻗어 나오는 박력 있는 구도 (`12mm ultra-wide lens close to subject, exaggerated perspective`) |
| 27 | 망원 렌즈 | `Telephoto lens 85mm` (`85mm-200mm`) | 멀리서 당겨 찍어 앞뒤 공간이 납작하게 압축됨 | 인물 비율이 단정하고 배경이 밀도 있게 달라붙는 영화적 초상 (`85mm telephoto lens, compressed background`) |
| 28 | 얕은 심도 | `Shallow focus` (`Shallow DOF / Bokeh`) | 피사체만 또렷하고 앞뒤 배경은 부드럽게 흐려짐 | 복잡한 배경에서 주인공 얼굴과 표정에만 시선 집중 (`shallow depth of field, creamy blurred bokeh background`) |
| 29 | 딥 포커스 | `Deep focus` | 가까운 전경부터 먼 배경까지 모두 선명하게 초점이 맞음 | 전경의 인물과 배경에서 동시에 벌어지는 사건을 다 보여줌 (`deep focus keeping foreground and background crisp`) |
| 30 | 랙 포커스 | `Rack focus` (`Focus pull`) | 한 컷 안에서 초점을 앞 인물에서 뒤 인물(또는 그 반대)로 옮김 | 관객의 주의를 자연스럽게 다른 대상에게 이동 (`rack focus shifting from foreground character to background figure`) |
| 31 | 리빌 구도 | `Reveal` (`Foreground wipe reveal`) | 벽이나 가림막 뒤에 숨어 있던 피사체와 공간을 전경 프레임 너머로 드러냄 | 새로운 공간이나 등장인물의 극적인 등장 (`foreground pillar framing a dramatic reveal of the scene`) |
| 32 | 3분할 구도 | `Rule of thirds` | 화면을 가로세로 3등분한 교차선 위에 인물을 배치하고 시선 쪽 여백을 둠 | 중앙 배치보다 안정적이면서 이야기가 흐르는 영화적 여백 (`composed on rule of thirds with leading room`) |

