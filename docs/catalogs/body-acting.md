---
axis:
- subject.gaze
- subject.gesture
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
sample_cues:
- Brief Gaze Drop
- Upward Side Avert
- Rapid Blinking
- Point to Chest
- Visible Swallow
- Aborted Reach
title: body-acting
description: '인물의 시선 방향(12종)과 손, 상체의 몸짓(14종)을 정하는 범용 연기 어휘 카탈로그. 이미지와 영상 생성 프롬프트에
  함께 쓰며, 표정과 고개 각도는 character-acting, 감정별 증거 묶음은 emotion-evidence가 맡는다.

  '
tags:
- catalog-entry
- body-acting
- catalog-body
source_path: catalogs/body-acting
id: pub_0b07c3573731
category: catalog
subcategory: common
updated_at: '2026-11-23T09:45:56.473Z'
---

# body-acting (인물의 시선 12종과 몸짓 14종 카탈로그)

인물 이미지와 영상에서 눈의 방향과 손, 상체의 움직임을 지정할 때 쓰는 범용 어휘 카탈로그다. 표정 근육과 고개 각도는 `character-acting`이, 영상의 숨과 말의 결은 `breath-voice`가, 감정별 증거 묶음은 `emotion-evidence`가 맡는다. 특정 캐릭터에 종속되지 않는다. 출처는 Foyege의 Seedance 2.5 연기 단편 해설(2026)과 일반 연기 연출 어휘다.

## 0. 쓰는 법

1. 항목을 골라 `cues`를 비트의 자연어 문장 재료로 쓴다. 항목 ID(`#brief-drop` 등)는 프롬프트에 넣지 않는다.
2. 영상에서는 시간과 길이를 붙인다. 「0.5초 미만」, 「두 문장 사이」, 「트리거 단어에서」처럼 언제 얼마나 하는지 적어야 동작이 비트에 맞춰 일어난다. 정지 이미지에서는 그 동작의 한 순간으로 바꿔 적는다(「손이 상대 쪽으로 뻗다 멈춘 채 공중에 머문다」).
3. 한 장면(영상이면 한 비트)에는 시선 하나와 몸짓 한두 개면 충분하다. 많이 넣으면 동작이 겹쳐 과장된 연기가 된다.
4. 같은 동작도 곁들이는 표정에 따라 뜻이 바뀐다. 「연기에서 읽히는 것」은 흔한 해석일 뿐이니 인물 목적과 함께 쓴다.

## 1. 시선 12선 (`axis: subject.gaze`)

| 항목 ID | 영문 캡션 | 한국어 의미 | 연기에서 읽히는 것 | 프롬프트 표기 (`cues`) |
|---|---|---|---|---|
| `#direct-hold` | `Direct Hold` | 직시 유지 | 추궁, 맞섬, 버팀 | `holds eye contact with the other person without looking away` |
| `#brief-drop` | `Brief Gaze Drop` | 짧은 시선 하강 | 결심 직전의 망설임 | `eyes drop to the floor for under half a second, then lift back` |
| `#avert-up-side` | `Upward Side Avert` | 위 옆으로 피하기 | 눈물 참기, 인정하지 못함 | `gaze breaks away up and to the side, avoiding the other's eyes` |
| `#avert-down` | `Downcast Avert` | 아래로 피하기 | 수치심, 죄책감, 체념 | `eyes lowered and kept down, not meeting the other's gaze` |
| `#look-away-return` | `Look Away and Return` | 피했다가 돌아오기 | 마음을 다잡고 다시 맞섬 | `looks away for a beat, then deliberately meets the other's eyes again` |
| `#distant-stare` | `Distant Stare` | 먼 곳 응시 | 충격, 회상, 넋이 나감 | `unfocused stare past the other person into the distance` |
| `#darting` | `Darting Eyes` | 흔들리는 눈 | 불안, 거짓말, 출구 찾기 | `eyes dart quickly between the other's face and the room` |
| `#side-glance` | `Side Glance` | 곁눈질 | 경계, 의심 | `glances sideways without turning the head` |
| `#searching` | `Searching Eyes` | 상대 얼굴 살피기 | 진의 확인, 매달림 | `eyes move between the other's eyes and mouth, searching for an answer` |
| `#slow-blink` | `Slow Blink` | 느린 깜빡임 | 감정 삼키기, 받아들임 | `one slow, heavy blink, eyes closed for a moment before reopening` |
| `#rapid-blink` | `Rapid Blinking` | 잦은 깜빡임 | 눈물 참기, 당황 | `blinks rapidly several times, fighting back tears` |
| `#glare` | `Fixed Glare` | 노려보기 | 분노, 위협 | `narrowed eyes locked onto the other person, head perfectly still` |

## 2. 몸짓 14선 (`axis: subject.gesture`)

| 항목 ID | 영문 캡션 | 한국어 의미 | 연기에서 읽히는 것 | 프롬프트 표기 (`cues`) |
|---|---|---|---|---|
| `#lean-in` | `Lean In` | 상체 앞으로 | 추궁, 압박 | `upper body leans sharply forward a few centimeters toward the other person` |
| `#recoil` | `Recoil` | 상체 뒤로 물림 | 충격, 거부 | `upper body recoils slightly backward` |
| `#step-back` | `Step Back` | 뒷걸음 | 감당하지 못함, 회피 | `takes one unsteady step backward` |
| `#chin-thrust` | `Chin Thrust` | 턱 내밀기 | 반항, 도전 | `chin pushed forward defiantly` |
| `#self-point` | `Point to Chest` | 자기 가슴 가리키기 | 자기 증명, 「나」 강조 | `hand briefly taps the speaker's own chest once on the stressed word` |
| `#point-other` | `Point at Other` | 상대 가리키기 | 비난, 지목 | `index finger jabs toward the other person` |
| `#fist-clench` | `Clenched Fist` | 주먹 쥐기 | 억누른 분노, 결의 | `fingers slowly curl into a tight fist at the side` |
| `#hand-to-mouth` | `Hand to Mouth` | 손으로 입 가리기 | 충격, 울음 막기 | `hand rises to cover the mouth` |
| `#arms-crossed` | `Arms Crossed` | 팔짱 | 방어, 거리 두기 | `arms folded tightly across the chest` |
| `#self-hold` | `Self-Hold` | 자기 팔 감싸기 | 불안, 스스로 버팀 | `one hand grips the opposite upper arm, as if holding oneself together` |
| `#shoulders-sag` | `Shoulders Sag` | 어깨 처짐 | 체념, 기운 빠짐 | `shoulders sag as the tension leaves the body` |
| `#shoulders-tense` | `Shoulders Tense Up` | 어깨 굳어 올라감 | 긴장, 움츠림 | `shoulders tense and rise toward the ears` |
| `#swallow` | `Visible Swallow` | 침 삼킴 | 감정 삼키기, 말 참기 | `a single visible, held-back swallow, throat moving` |
| `#aborted-reach` | `Aborted Reach` | 손 뻗다 멈춤 | 다가가고 싶지만 못 함 | `hand starts to reach toward the other person, stops midway and falls` |

