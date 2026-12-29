---
title: seedance-acting-prompt
description: 'AI 영상에서 대사, 표정 변화, 호흡과 멈춤, 시선 회피, 울음 참기와 터뜨리기 같은 인물 연기를 시간 순서로 지시하는
  프롬프트를 짠다(Foyege의 Seedance 2.5 연기 공식: 3계층 구조, 비트마다 8차원, 자연어 먼저 AU는 보조). 대사 장면, 감정
  연기, 립싱크 연기, 말없는 리액션 샷, 두 사람이 말을 끊고 겹치거나 말이 막히는 대화(Foyege 제4강)의 프롬프트를 쓸 때 사용한다. 한
  순간의 표정 어휘는 character-acting, 카메라 무빙 중심 장면은 seedance-video-gen이 맡는다.

  '
tags:
- skill
- common-skill
- seedance-acting-prompt
- skill-body
source_path: skills/seedance-acting-prompt
id: pub_9172ce93ba73
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:12.524Z'
---

# seedance-acting-prompt

AI 영상에서 인물의 대사, 립싱크, 시간별 감정 변화가 중심인 장면의 프롬프트를 설계한다. API 호출, 입력 에셋 역할, 접촉판 검증은 `seedance-video-gen`을 따른다.

```link
call: seedance-video-gen
when: 이 스킬로 프롬프트를 다 짠 뒤 실제로 생성하고 검증할 때 (아직 읽지 않았으면)
```

## 1. 적용 범위와 분담

- **적용**: 대사와 립싱크, 표정 변화, 호흡과 멈춤, 시선 회피, 울음 참기와 터뜨리기, 두 사람의 대화, 한 샷 안 다중 감정 변화, 말없는 리액션 샷. 말차례 겹침과 말 막힘 대화는 10절을 추가한다.
- **`character-acting`과 분담**: 정적인 순간 상태(비트의 시작/종료 표정, 고개 각도)는 `character-acting`에서 고르고, 이 스킬은 상태 간 시간 전이를 설계한다.
- **카메라 타임블록과 분담**: 액션/추적/오빗 등 카메라 무빙 중심 샷은 `seedance-video-gen`의 1.5~2.5초 카메라 타임블록을 쓴다. 연기 샷은 길게(5~20초) 잡고 고정 또는 미세 푸시인만 두며 샷 내부를 연기 비트로 쪼갠다.
- **다인 장면(3인 이상)**: 카메라 이동으로 3인 이상을 차례로 드러내면 먼저 `seedance-ensemble-blocking`으로 신원/공간/동선을 고정하고 시간 코드 안 연기 칸만 이 스킬 공식으로 채운다.

```link
call: seedance-ensemble-blocking
when: 셋 이상의 인물이 한 공간에서 카메라 이동과 함께 드러나는 장면일 때
```

## 2. 사전 설계 4요소

프롬프트 작성 전 장면마다 아래 4가지를 먼저 정의한다.

| 요소 | 정의할 내용 |
|---|---|
| WHY 인물 목적 | 인물이 상대에게서 얻으려는 것과 지금 말하는 이유 |
| CUE 트리거 대사 | 감정 균형이 바뀌는 문장과 어절 |
| ACT 가시적 동작 | 눈썹, 눈꺼풀, 입꼬리, 호흡, 상체 기울기의 눈에 보이는 변화 |
| NO 금지 반응 | 이 구간에서 아직 드러나면 안 되는 감정과 동작 |

## 3. 프롬프트 3계층 구조

외모, 카메라, 연기가 간섭하지 않도록 반드시 아래 순서로 3계층을 분리한다.

1. **전역 제어 (Global Control)**:
   - 형식: 길이, 화면비, 24fps, 필름 질감, 원어 대사 동시 녹음.
   - 공간과 조명: 시대, 장소, 주광원 방향과 색온도, 색조(상업 광고 같은 매끈한 톤 배제, 조명 어휘는 조명 카탈로그 사용).
   - 인물: 나이, 인종, 피부 질감, 의상, 머리, 목소리 톤, 실존 배우 유사 금지, 얼굴 일관성 유지.
   - 180도 축선: 인물 간 거리와 좌우 고정(예: A 화면 왼쪽, B 화면 오른쪽)으로 컷 간 시선 일치 유지.
   - 음향과 금지: 배경음악, 과장된 효과음, 자막, 워터마크, 얼굴 변형, 연극식 과장 몸짓 금지. 실제 호흡, 침 삼킴, 공간 반사음 유지.
   - 전역에서 정한 외모, 의상, 목소리는 아래 계층에서 되풀이하지 않는다.
2. **샷 타임라인 (Shot Timeline)**: 샷별 시간 구간, 피사체, 샷 크기, 렌즈(구도 카탈로그 사용), 카메라 움직임, 전환(하드 컷)을 먼저 지정한다.
3. **연기 제어 (Acting Beats)**: 샷 내부를 2~5초 비트로 나누고 비트마다 4절의 8차원을 채운다.

## 4. 연기 비트의 8차원 공식

비트마다 8개 항목을 모두 채운다. 비트 길이는 대사를 실제 속도로 소리 내어 읽은 시간에 멈춤과 호흡을 더해 산정한다.

1. **시간대**: 샷 안의 초 범위.
2. **인물 목적**: 이 순간의 심리적 목표.
3. **감정 변화**: 「유지하려는 상태 -> 드러나는 상태」 1줄.
4. **대사와 트리거 단어**: 립싱크할 원어 대사 원문만 따옴표 안에 적는다. 트리거/강조 어절은 따옴표로 다시 적지 않고 위치로 가리킨다(예: 첫 문장의 끝 두 단어). 다시 따옴표로 적으면 모델이 그 말을 반복 발화한다(`seedance-video-gen` 3절).
5. **얼굴 동작과 AU**: 자연어로 보이는 근육 변화를 먼저 쓰고 끝에 보조 교정 줄(`Auxiliary facial control: ...`)로 AU 코드와 강도를 붙인다(6절).
6. **시선과 몸**: 직시/회피, 회피 방향과 길이(예: 0.5초 미만 아래로), 상체 기울기, 손짓.
7. **목소리, 호흡, 멈춤**: 음량, 속도, 높낮이, 들숨 위치, 멈춤의 길이와 결단 의도.
8. **종료 상태와 금지 반응**: 비트 종료 상태(다음 비트의 시작 상태)와 이 비트에서 금지하는 반응.

대사 비트는 말하기 전 상태(앞 비트 8칸), 트리거 대사, 강조 단어, 시선과 몸, 호흡과 멈춤, 종료 상태의 6요소를 확인한다. 두 사람 대화는 10절의 2칸(말차례 변화, 상대 반응)을 추가한다.

6칸과 7칸은 아래 카탈로그의 `cues`를 문장 재료로 쓴다(항목 ID는 프롬프트에 넣지 않는다).

```link
pick: catalog
axis: [subject.gaze, subject.gesture]
```

```link
pick: catalog
axis: [subject.breath-voice]
```

## 5. 감정 곡선 설계

- **단계적 축적**: 처음부터 울거나 소리 지르게 하지 않고 방어에서 균열로 쌓는다(예: 반격 -> 자기 증명 -> 균열 -> 첫 파열 -> 고백). 단일 감정을 긴 시간 지시하면 표정이 고정된다.
- **금지 반응과 해제**: 「눈물 고임까지 허용, 한 줄기부터 금지」처럼 허용/금지 단계를 함께 적고 지정한 절정 비트에서만 푼다. 눈물이 아예 없어야 하는 장면에는 젖음도 적지 않는다(`seedance-video-gen` 3절).
- **강도 여유**: 낮은 강도로 시작해 트리거 어절에서 짧은 정점을 낸 뒤 곧바로 눌러 다음 고조 여지를 남긴다.
- **리액션 샷 분할**: 말없이 듣는 샷도 비트로 쪼개고 말하는 인물의 대사는 오프스크린으로 이어 간다.

## 6. 얼굴 동작: 자연어 우선, AU 보조

- 일상어로 보이는 동작(부위, 방향, 속도)을 먼저 쓰고 문단 끝에 `Auxiliary facial control: AU1-C, AU15-B, AU17-C, gradual onset` 형태로 덧붙인다.
- 같은 AU도 시선, 입매, 상체와 조합해 의미를 결정한다.
- 모든 동작에 Onset(시작) -> Apex(정점) -> Offset(소멸)의 빠르기를 지정한다.
- 조합 표정은 `character-acting` 1절, 단일 AU와 강도 표기는 아래 절을 참조한다.

```link
include: character-acting
section: "3. 영상 연기용 단일 AU와 강도"
note: 단일 AU 어휘와 강도 표기만
```

## 7. 추상 감정어의 물리적 증거 치환

슬픔, 분노, 수치심 같은 추상 명사를 지우고 4가지 가시적 증거로 바꿔 쓴다.

| 증거 | 작성 기준 | 예시 (슬픔) |
|---|---|---|
| 방향 | 부위와 이동 방향 | 눈썹 안쪽이 올라가고 입꼬리가 내려간다 |
| 속도 | 변화의 빠르기 | 천천히 올라가고 턱 근육이 긴장되기 시작한다 |
| 억제 | 시도와 막힘의 충돌 | 말을 이으려 입을 열지만 바로 소리를 내지 못한다 |
| 금지 | 아직 금지할 반응 | 눈가가 젖지만 눈물은 아직 떨어지지 않는다 |

- 치환 예: `The woman is very sad.` -> `Her inner brows slowly rise, her lip corners sink slightly, and her jaw muscles begin to tense. She opens her mouth to go on but cannot make a sound at once. Her eyes grow wet, but no tear may fall yet. Auxiliary facial control: AU1-B, AU15-B, AU17-B, gradual onset.`
- 막막할 때는 얼굴 5구역(눈썹, 눈, 콧방울, 입술, 턱)에 대해 수축 위치, 방향, 강도, 촉발 어절을 일상어로 먼저 적은 뒤 AU와 시간축에 붙인다.
- 자주 쓰는 12감정 묶음과 눈물 단계는 아래 카탈로그를 출발점으로 삼는다.

```link
pick: catalog
axis: [subject.emotion]
```

## 8. 템플릿

API 프롬프트는 한 언어로 통일하며(영어 권장) 대사만 립싱크할 원어로 따옴표 안에 넣는다. 샷 안에 비트가 여럿이면 `01`~`08`을 반복하고 전역의 외모/목소리는 되풀이하지 않는다.

```text
[Layer 1: Global Control]
- Format: <30>s, live-action film look, native-language dialogue recorded in sync, <21:9>, 24fps, subtle 35mm film grain.
- Space and light: <era>, <location>, <key light direction and color temp>, <muted palette>. No commercial-ad gloss.
- Characters: A = <age, ethnicity, skin texture, wardrobe, hair, voice tone>. B = <...>. Do not resemble any real actor. Keep both faces consistent, no face morphing.
- Axis: 180-degree rule. A stays screen-left, B stays screen-right, about <1> meter apart, eyelines matched across every cut.
- Sound and limits: no background music, no exaggerated sound effects, no subtitles, no watermark, no theatrical gestures. Keep real breathing, swallowing and room reflections.

[Layer 2: Shot Timeline]
- Shot 1 [0.0s-<3.7>s]: <A>, <85mm chest-up close-up>, <locked-off camera>. Held-back anger, short burst on the last words, hard cut.
- Shot 2 [<3.7>s-<23.0>s]: <B>, <over-the-shoulder close-up>, <static with a subtle push-in>. Contains beats 2-1 to 2-<5>.
- Shot 3 [<23.0>s-<29.0>s]: <A>, silent reaction close-up while B keeps talking off-screen. Three reaction beats.
- Shot 4 [<29.0>s-<30.0>s]: <B>, extreme close-up, hard cut. Release point of the held-back tears.

[Layer 3: Acting Beats]
Beat <2-4> [<16.5>s-<20.0>s]
01 Time: <16.5s-20.0s>
02 Objective: <she wants him to acknowledge her pain, but refuses to collapse>
03 Emotional shift: <defensive anger cracking> -> <voice breaks, vulnerable truth shows>
04 Line and trigger: "<What about my life? What about me?>" Trigger: <last two words of first sentence>. Stress: <last word>.
05 Face (natural language first): <inner brows rise higher, eyes brim with tears, nostrils tremble slightly, lips close then reopen, jaw tightens>. Auxiliary facial control: <AU1-C, AU15-B, AU17-C>, <gradual onset>.
06 Gaze and body: <looks straight into his eyes on first sentence, gaze drops under 0.5s between sentences, meets his eyes again without aggression>
07 Voice, breath and pause: <loud and sharp first sentence> -> <one short sharp inhale> -> <second sentence lighter and slower>
08 End state and forbidden: <wet eyes, aggression gone>. Forbidden: <tears rolling down cheek, audible sobbing>.
```

## 9. 생성 설정과 검증

- 대사가 있으면 `generate_audio`를 켠다. 최대 `duration: 30` 안에 대사와 비트를 맞춘다.
- API 화면비 `ratio`는 와이드 `21:9`, 기본 `16:9`를 쓴다(`20:9` 미지원).
- 정본 인물을 시드로 쓰면 `seedance-video-gen`의 입력 에셋 규칙을 따른다.
- 접촉판 검증: 30초 영상은 `fps=1,scale=480:-1,tile=6x5`로 전 구간을 보고, 비트 경계와 트리거 어절 시각은 개별 프레임(`ffmpeg -y -ss <초> -i output.mp4 -frames:v 1 beat.jpg`)으로 확인한다.
  1. 비트마다 표정이 실제로 바뀌었는가(고정 표정 + 입만 움직임 실패).
  2. 금지 반응이 지켜지고 지정 지점에서만 해제됐는가.
  3. 컷 간 180도 축선과 시선이 맞고 리액션 샷에서 카메라가 화자로 넘어가지 않았는가.
  4. 샷 사이에서 얼굴과 의상이 무너지지 않았는가.
  5. 대화 장면이면 10절 끝의 3가지 청취/시청 검증을 추가 확인한다.

## 10. 두 사람의 대화: 말차례, 끼어들기, 말 막힘

### 말차례 설계

끼어들기는 4상태로 분해해 설계한다(모든 대화에 남용하지 않는다).

| 단계 | A (기존 화자) | B (끼어드는 쪽) |
|---|---|---|
| 트리거 단어 전 | 문장을 이어 감 | 듣고 있으며 말차례 미확보 |
| 트리거 단어 청취 | 문장 미종료 | 들숨, 입 살짝 열기, 시선 전환으로 진입 준비 |
| 잠깐 겹침 | 자연스러운 끝소리 유지 (급정지 금지) | 낮은 음량으로 약 0.1초 먼저 진입, 약 0.2초 겹침 |
| 넘어감 | 말을 거두고 듣는 쪽 전환 | 말차례 확보 후 목적 완수 |

### 반응별 목적 구분

| 반응 | 인물 목적 |
|---|---|
| 끼어들기 | 결론이 떨어지기 전 상대 말을 막고 부정 |
| 되풀이 | 서둘러 해명하며 설득 시도 (두 번째 강세 더 또렷함) |
| 침묵 | 정보를 삼키며 대답을 찾는 중 (숨은 쉬되 바로 잇지 않음) |
| 말 바꾸기 | 너무 많이 드러낸 원래 문장을 도중에 전환 |
| 다시 매끄럽게 | 제 아픔을 잠시 누르고 상대 위로 목적 완수 |

### 말 막힘과 억누른 슬픔

- **말 막힘**: 인정하기 힘든 핵심 단어에서만 입 모양과 얕은 실패 들숨을 함께 지시한다(자막 말줄임표만 쓰지 않는다). 짧은 비트 하나에 말더듬/되풀이/말 바꾸기/침묵을 섞지 않고 하나만 고른다.
- **억누른 슬픔**: 생리적 누출(붉어진 눈시울, 삼킴, 흔들린 숨) + 자기 통제(시선 회피, 눈물 억제, 말 거둠) + 상대 배려 목적(자책하는 상대를 위로하며 끝까지 말함)의 세 힘을 함께 배치하고, 말한 뒤에도 아픔이 남도록 한다.

### 대화 프롬프트 추가 항목

3절의 3계층에 아래를 추가한다.
- 전역 제어와 샷 타임라인 사이에 `[Character Objectives]`(인물별 WHY) 배치.
- 대화 비트에 `09 Floor`(말차례 변화와 겹침 길이), `10 Listener`(화면 밖 포함 듣는 쪽 반응) 2칸 추가.
- `[Sound and limits]`에 미완성 문장 자동 완성 금지, 지정 자리 외 말더듬 금지, 컷 간 숨/감정 연속(평온한 얼굴로 초기화 금지) 명시.
- 컷 전환 시 앞 샷 끝 상태와 다음 샷 시작 상태(화자, 들숨, 미완성 문장, 오프스크린 대사)를 맞물려 적는다. B는 트리거 단어를 들은 뒤 반응하고, A로 돌아오면 끊긴 상태를 이어 간다.

```text
[Character Objectives]
A wants to explain why he left, but cannot bring himself to say it was his fault.
B wants the truth, but does not want A to carry all the blame alone.

Beat 2 [4.0s-8.0s]
04 Line and trigger: A: "<It was all because of me.>" Trigger for B: <last three words of A's line>.
09 Floor: B cuts in about 0.1s before A finishes, at low volume: "<No.>" Voices overlap about 0.2s; A's last word keeps its natural tail and is never cut to silence.
10 Listener: B's eyes stay on A while she cuts in.

[Sound and limits]
Do not auto-complete interrupted or unfinished lines. Only A's statements about himself stall; not every line stutters. Across cuts keep the same breath and emotion; never restart from a calm face.
```

### 생성 후 검증 (먼저 듣고 그다음 본다)

1. 두 목소리가 실제로 겹쳤는가(순차 낭독이면 말차례/소리 지시 수정).
2. 말 막힘이 숨과 입 모양에 함께 나왔는가.
3. 컷 전환 뒤 앞 샷의 감정과 숨이 이어졌는가.

수정 시 전체를 다시 쓰지 않고 실패한 계층 하나만 고친다.
