---
axis:
- subject.emotion
applies_to:
  media:
  - still
  - video
  operations:
  - plan
  - generate
sample_cues:
- Holding Back Tears
- Suppressed Anger
- Bitter Self-Mockery
- Forced Composure
title: emotion-evidence
description: '슬픔, 분노, 수치심 같은 감정어 대신 얼굴과 몸에 남는 증거(방향, 속도, 억제, 금지)로 감정을 지시하는 감정별 묶음
  12종과 눈물 단계 카탈로그. 이미지와 영상 생성 프롬프트에 함께 쓴다.

  '
tags:
- catalog-entry
- emotion-evidence
- catalog-body
source_path: catalogs/emotion-evidence
id: pub_5bb3973adb20
category: catalog
subcategory: common
updated_at: '2026-11-23T09:46:04.498Z'
---

# emotion-evidence (감정별 물리적 증거 12종과 눈물 단계 카탈로그)

「슬프다」, 「화났다」 같은 감정어 대신 얼굴과 몸에 남는 증거로 감정을 지시할 때 쓰는 범용 카탈로그다. 인물 이미지와 영상에 함께 쓴다. 감정마다 네 가지 증거(방향, 속도, 억제, 금지), 곁들일 시선과 몸짓과 호흡, AU 보조 교정, 정지 이미지용 표기와 영상용 표기를 묶었다. 출처는 Foyege의 Seedance 2.5 연기 단편 해설(2026, 「AI는 수치심을 볼 수 없지만 수치심이 남긴 증거는 볼 수 있다」)이다.

## 0. 쓰는 법

1. 감정어를 프롬프트에 쓰지 않고 가장 가까운 묶음을 출발점으로 고른 뒤, 인물 목적과 상황에 맞게 고쳐 쓴다. 그대로 붙여 넣으면 모든 인물이 같은 연기를 한다.
2. 정지 이미지는 「정지」 표기를, 영상은 「영상」 표기와 속도, 억제, 금지를 쓴다. 영상에서 감정이 바뀌면 비트마다 다른 묶음을 고르고 앞 묶음의 금지를 뒤 묶음에서 푼다.
3. 「곁들이기」의 항목 ID는 시선과 몸짓(`body-acting`), 호흡과 목소리(`breath-voice`, 영상만), 표정과 고개(`character-acting`) 카탈로그의 항목이다. AU 강도 표기(A~E)는 `character-acting` 3절을 따른다.
4. 자연어 표기를 먼저 쓰고 AU는 문단 끝 보조 교정 줄로 붙인다.

## 1. 감정별 증거 12선 (`axis: subject.emotion`)

### `#held-back-tears` 울음 참기 (`Holding Back Tears`)
- 증거: 방향은 눈썹 안쪽이 오르고 입꼬리가 처지며 턱에 주름이 잡힌다. 속도는 비트 내내 조금씩. 억제는 말을 이으려 하지만 목이 막힌다. 금지는 `#tear-2` 이상.
- 곁들이기: `#rapid-blink`, `#swallow`, `#shaky-breath`. AU 보조 `AU1-B, AU15-B, AU17-C`.
- 정지: `inner brows raised, lip corners pulled down, chin puckered, eyes wet and glistening but no tear has fallen`
- 영상: `the inner brows slowly rise and the chin starts to pucker while fighting the urge to cry; tries to speak but the throat closes for a moment`

### `#suppressed-anger` 억눌린 분노 (`Suppressed Anger`)
- 증거: 방향은 눈썹이 내려 모이고 눈꺼풀과 입술이 조여진다. 속도는 낮게 유지. 억제는 말이 낮고 짧게 끊긴다. 금지는 고함과 큰 손짓.
- 곁들이기: `#glare`, `#fist-clench`, `#through-teeth`. AU 보조 `AU4-B, AU7-B, AU23-C`.
- 정지: `brows lowered and drawn together, lower lids tightened, lips pressed thin, jaw clenched, eyes locked on the other person`
- 영상: `keeps the anger down, speaking low and clipped through a tight jaw; the brows stay lowered and the lips barely part`

### `#anger-burst` 짧게 터지는 분노 (`Brief Anger Burst`)
- 증거: 방향은 콧방울이 벌어지고 입과 턱이 열리며 상체가 앞으로 나온다. 속도는 트리거 어절에서 급히 정점, 곧바로 재통제. 억제는 터진 직후 입을 다문다. 금지는 장면 내내 이어지는 고함.
- 곁들이기: `#glare`, `#lean-in`, `#volume-spike`. AU 보조 `AU4-C, AU25+26-C`(정점에서만).
- 정지: `nostrils flared, mouth open mid-shout, brows hard down, upper body thrust forward`
- 영상: `on the trigger words the nostrils flare, the mouth opens and the volume spikes, then the mouth snaps shut and the face is pulled back under control`

### `#hurt-defiance` 상처를 숨긴 반격 (`Hurt Defiance`)
- 증거: 방향은 눈이 커지고 콧등이 찡그려지며 윗입술이 들려 이가 보인다. 속도는 빠르고 날카롭게. 억제는 상처를 분노로 덮는다. 금지는 눈물과 목소리 떨림.
- 곁들이기: `#direct-hold`, `#lean-in`, `#chin-thrust`, `#through-teeth`. AU 보조 `AU4-C, AU5-B, AU9-B, AU10-B, AU20-B`.
- 정지: `leaning forward with the chin thrust out, eyes wide, nose wrinkled, upper lip raised to bare the teeth, no trace of tears`
- 영상: `leans in fast, chin out, and fires the words back through the teeth, sharp and quick, refusing to show any hurt`

### `#pleading` 인정받고 싶은 호소 (`Pleading for Recognition`)
- 증거: 방향은 눈썹 안쪽이 오르고 아래 눈꺼풀에 물기가 비친다. 속도는 서서히. 억제는 물러서지 않고 상대를 본다. 금지는 무너지는 것과 `#tear-2` 이상.
- 곁들이기: `#direct-hold`에서 `#searching`으로, `#self-point`. AU 보조 `AU1-B, AU4-A`.
- 정지: `inner brows raised and drawn together, lower lids wet, steady eyes searching the other's face, a hand pressed to the chest`
- 영상: `holds the other's gaze without backing down; the look shifts from attack to self-justification, the inner brows rise and the lower lids grow wet`

### `#bitter-self-mockery` 고통스러운 자조 (`Bitter Self-Mockery`)
- 증거: 방향은 눈을 크게 뜨고 눈썹이 오르며, 웃음기 없는 입꼬리 경련 뒤 입꼬리가 처지고 고개가 기운다. 속도는 경련은 짧게, 처짐은 천천히. 억제는 웃으려 하지만 웃음이 되지 않는다. 금지는 눈가까지 웃는 진짜 미소.
- 곁들이기: `#direct-hold`, 고개 `#head-roll`. AU 보조 `AU1+2-B`, 한쪽 `AU12-A` 뒤 `AU15-B`.
- 정지: `eyebrows raised, eyes wide, one lip corner twitched up in a humorless half-smile, head tilted slightly`
- 영상: `the eyes open wide and the brows lift; a humorless twitch pulls one lip corner up, then the corners sink and the head tilts slightly`

### `#shame` 수치심 (`Shame`)
- 증거: 방향은 시선과 고개가 내려가고 어깨가 안으로 말린다. 속도는 천천히 가라앉는다. 억제는 상대를 보려다 다시 떨군다. 금지는 직시.
- 곁들이기: `#avert-down`, `#shoulders-tense`, `#held-breath`, 고개 `#chin-down`. AU 보조 `AU15-A, AU17-A`.
- 정지: `head bowed, eyes kept down, shoulders curled inward, lips pressed together, unable to meet the other's gaze`
- 영상: `the gaze sinks to the floor and the head slowly follows; tries once to look up, then drops the eyes again`

### `#fear` 두려움 (`Fear`)
- 증거: 방향은 눈썹이 위로 모이며 눈이 커지고 입꼬리가 옆으로 당겨지며 상체가 물러난다. 속도는 급하게. 억제는 소리를 삼킨다. 금지는 비명(장면이 원할 때만 푼다).
- 곁들이기: `#darting`, `#recoil`, `#sharp-inhale`. AU 보조 `AU1+2-C, AU4-B, AU5-C, AU20-B`.
- 정지: `brows raised and pulled together, eyes wide with white showing above the irises, lips stretched sideways, body pulled back`
- 영상: `a sharp inhale, the eyes widen and dart, the lips stretch sideways and the upper body recoils`

### `#frozen-shock` 충격으로 얼어붙음 (`Frozen Shock`)
- 증거: 방향은 눈썹과 윗눈꺼풀이 오르고 입이 벌어진 채 멈춘다. 속도는 순간적으로, 그 뒤 정지. 억제는 말이 나오지 않는다. 금지는 곧바로 이어지는 대답.
- 곁들이기: `#distant-stare`, `#hand-to-mouth`, `#blocked-speech`. AU 보조 `AU1+2-C, AU5-C, AU25+26-B`.
- 정지: `brows and upper lids raised, mouth hanging open, body frozen mid-motion`
- 영상: `the face freezes the instant the words land: brows up, eyes wide, mouth slightly open, no sound for a full second`

### `#resignation` 체념 (`Resignation`)
- 증거: 방향은 눈꺼풀이 무거워지고 입꼬리가 약하게 처지며 어깨가 내려간다. 속도는 천천히 힘이 빠진다. 억제는 하려던 반박을 거둔다. 금지는 다시 언성을 높이는 것.
- 곁들이기: `#avert-down` 또는 `#distant-stare`, `#shoulders-sag`, `#long-exhale`, `#volume-drop`. AU 보조 `AU15-A, AU43-A`.
- 정지: `heavy half-lowered eyelids, lip corners slightly down, shoulders slumped, gaze resting on nothing`
- 영상: `a long exhale through the nose, the shoulders sag and the eyelids grow heavy; the next words come quieter and slower`

### `#forced-composure` 괜찮은 척 (`Forced Composure`)
- 증거: 방향은 입꼬리는 오르지만 눈가는 움직이지 않고 턱에 힘이 들어간다. 속도는 미소가 너무 빨리 생기고 끝이 떨린다. 억제는 무너지려는 얼굴을 미소로 덮는다. 금지는 눈가 웃음과 `#tear-2` 이상.
- 곁들이기: `#direct-hold` 뒤 `#brief-drop`, `#swallow`, `#held-breath`. AU 보조 `AU12-B`(AU6 없이), `AU17-B`.
- 정지: `a polite closed-mouth smile that does not reach the eyes, chin tense, eyes slightly wet`
- 영상: `puts on a quick smile that never reaches the eyes; the chin tightens and the smile trembles at the edges for a moment`

### `#relief` 안도 (`Relief`)
- 증거: 방향은 이마와 눈썹이 풀리고 눈이 잠시 감기며 어깨가 내려간다. 속도는 긴장이 한 번에 빠진다. 억제는 웃음이나 울음이 같이 새어 나온다. 금지는 큰 환호.
- 곁들이기: `#slow-blink`, `#shoulders-sag`, `#long-exhale`. AU 보조 `AU43-B`(잠시), `AU12-A`.
- 정지: `forehead and brows relaxed, eyes softly closed, shoulders dropped, a faint smile beginning`
- 영상: `the brows unknot, the eyes close for a moment and a long breath leaves the chest; a faint, shaky smile follows`

## 2. 눈물과 울음의 단계

금지 반응을 적을 때 지금 허용하는 단계와 금지하는 단계를 함께 쓴다(예: `#tear-1`까지 허용, `#tear-2` 이상 금지). 영상에서는 해제 비트에서 한 단계씩 올리고, 정지 이미지는 한 단계만 적는다.

| 항목 ID | 단계 | 프롬프트 표기 (`cues`) |
|---|---|---|
| `#tear-0` | 젖은 눈가 | `eyes glistening, rims slightly wet` |
| `#tear-1` | 눈물 고임 | `tears pooling along the lower lids without falling` |
| `#tear-2` | 한 줄기 | `a single tear rolls down one cheek` |
| `#tear-3` | 소리 없는 울음 | `tears streaming silently, lower lip trembling` |
| `#tear-4` | 오열 | `open sobbing, shoulders shaking, breath hitching` |

영상의 금지 줄 예: `Forbidden: no tear may roll down the cheek yet; the eyes may only glisten and pool.`

