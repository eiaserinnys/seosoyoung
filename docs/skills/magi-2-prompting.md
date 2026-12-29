---
title: magi-2-prompting
description: 'Higgsfield의 오디오-비디오 생성 모델 MAGI-2(`magi_2`) 전용 프롬프트를 6요소 순서, 초 단위 타임코드와
  화면 가로 좌표(`x %`), 4층 사운드 잠금, 멀티모달 레퍼런스(`@Image`, `@Video`, `@Audio`) 역할 분리, 시간 지정
  샷 리스트와 `POSITIVE LOCKS`로 설계한다. "MAGI-2 프롬프트", "MAGI-2로 영상 만들자", `magi_2` 클립이나 15~30초
  멀티샷·원테이크 프롬프트를 작성할 때 사용한다. CLI 비용 계산과 제출은 higgsfield-generate가 맡는다.

  '
tags:
- skill
- common-skill
- magi-2-prompting
- skill-body
source_path: skills/magi-2-prompting
id: pub_29a7df8c835f
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:12.608Z'
---

# magi-2-prompting

Sand.ai의 오디오-비디오 동시 생성 모델 MAGI-2(`magi_2`, Higgsfield CLI/웹 독점)의 프롬프트, 입력 모드, 타임라인을 설계한다. 계정 로그인 확인, 크레딧 계산, 잡 제출과 대기는 `higgsfield-generate`를 따른다.

```link
call: higgsfield-generate
when: 프롬프트 설계를 마친 뒤 크레딧 비용을 셈하고 Higgsfield CLI로 제출할 때
```

## 1. 모델 사양, CLI 제약과 예산

MAGI-2는 저해상도 초안 모드(`--draft`)가 없으며 모든 생성이 **1080p, 25fps**, 종횡비 무관 **초당 2.5크레딧**(4초 10, 10초 25, 30초 75크레딧)이다.

| CLI 인자 (`magi_2`) | 허용 값 (기본값) | 호출 규칙 |
|---|---|---|
| `--duration` | `4`~`30` 정수 (`5`) | 30초(75크레딧) 본 생성 전 반드시 **4~6초(10~15크레딧)**로 구도, 캐릭터 고정, 립싱크를 사전 시험한다 |
| `--aspect_ratio` | `16:9`(기본), `21:9`, `4:3`, `1:1`, `3:4`, `9:16` | 가로 `16:9`, 숏츠/릴스 `9:16`, 세로 무드 필름 `3:4` |
| `--resolution` | `1080p` (고정) | 4K 및 720p 초안 미지원 |
| `--generate_audio` | `true`(기본), `false` | 완전 무음 클립은 `--generate_audio false`로 끈다 |
| `--enhance_prompt` | `false`(기본), `true` | 타임코드, 좌표, `POSITIVE LOCKS` 직접 통제 시 `false` 유지 |
| `--start-image`, `--end-image` | 시작/종료 프레임(선택) | `--end-image`는 `--start-image` 필수. **레퍼런스 미디어와 동시 사용 불가** |
| `--image-references`, `--video-references`, `--audio-references` | 이미지 최대 10, 영상 5, 오디오 5 (합계 20) | 본문에서 `Image 1`, `Video 1`, `Audio 1`(웹 `@[Image 1](image_1)`)로 지칭. **시작/종료 프레임과 동시 사용 불가** |

- **재시도 예산**: 원하는 페이싱과 무결점 테이크 확보까지 편당 평균 약 7회 시도가 필요하다. 비용 산정 시 4~6초 사전 시험과 재시도 예산을 합산하며, 총 24크레딧 이상이면 제출 전 디렉터 확인을 받는다(`higgsfield-generate` 2절).
- **단일 변수 수정**: 재시도 시 피사체, 카메라, 타이밍, 오디오 중 한 번에 한 블록만 수정한다.

## 2. 프롬프트 6요소 순서와 블록 구조

고정된 시각 디테일을 먼저 선언하고 움직임을 뒤에 배치한다: **피사체(Subject) -> 장면(Scene) -> 액션(Action) -> 조명(Light) -> 카메라(Camera) -> 사운드(Sound)**.

단일 샷은 60~120단어, 대사/폴리/멀티컷 샷은 아래 대문자 블록 구조(250~500단어)로 빈칸 없이 명세한다(적지 않은 설정은 모델이 자동 보완하지 못한다).

```text
ACTIVE REFERENCES: (레퍼런스 사용 시 최상단)
  image 1 (front) and image 2 (three-quarter) define the character's face and hairstyle; image 3 defines the outfit; image 4 defines overall build and proportions. The references set identity only, not the location, light or camera.
SCENE CONTEXT:
  길이, 샷 구성(one continuous take 또는 N shots with hard cuts at Xs and Ys), 시간대와 장소, 사건, 톤(real, unpolished, never like an advert).
CAMERA AND LENS:
  카메라 종류(digital cinema / 35 mm film), 렌즈 화각(예: 80-degree wide anamorphic T1.5 / 40-degree T2 / 29-degree macro T2.8), 지지 방식(locked tripod / slider dolly / handheld), 거리와 높이, 단일 카메라 무브(예: one slow push-in by 10.0s; no zoom, no cuts).
CHARACTER (또는 HANDS / PEOPLE):
  인종, 나이, 얼굴, 헤어, 의상/신발 고정 디테일 2~3개, 움직임의 물리 특성.
LOCATION MAP & FIRST FRAME SPATIAL BLOCKING:
  전경/중경/원경 배치와 첫 프레임 가로 좌표(%).
  예: campfire right foreground (x 65% to 90%, lower third); character middle ground (x 35% to 55%); chair screen-left (x 15% to 30%).
ACTION TIMING:
  초 단위 구간별 단일 연속 동작과 큰따옴표 대사.
  - 0.0s to 3.6s: ... says with precise lip sync: "..."
  His/Her lips stay still outside the quoted lines.
VOICE AND DELIVERY:
  목소리 높낮이와 질감, 속도, 휴지, 감정 톤, 시선(never like a presenter or an advert).
PHYSICS:
  바람, 무게 반응, 액체/얼음/연기/증기 물리 법칙.
LIGHTING:
  주광원/보조광 종류, 화면 기준 입사 방향, 색온도, 그림자와 반사광(natural color, slightly underexposed, not over-graded).
AUDIO:
  0.0s부터 큰 소리순: 1) 대사/보이스오버, 2) 접촉 동기화 폴리, 3) 공간 앰비언트(주기 명시), 4) 음악 또는 "No music."
POSITIVE LOCKS:
  전 구간 불변 조건(좌우 위치, 미러링 금지, 렌즈 응시 금지, 얼굴/의상/소품 유지, 화면 글자/자막/라벨/로고 금지).
```

## 3. 사운드 4층 제어와 대사 규칙

사운드 지시가 없으면 모델이 임의로 음악이나 효과음을 넣는다. 모든 프롬프트에 `AUDIO` 블록을 넣고 큰 소리순(**대사 -> 폴리 -> 앰비언트 -> 음악**)으로 명시한다.

1. **현장 대사 vs 보이스오버**:
   - 현장 대사: 화자, 시간 구간, `"with precise lip sync"`, 큰따옴표(`"..."`) 원문 인용, 끝에 `"His/Her lips stay still outside the quoted lines"` 필수 추가.
   - 보이스오버: `"VOICEOVER: a calm female voice, off-screen; her lips do not move: at 2.0s \"...\""`처럼 오프스크린과 입술 정지 명시.
   - 다국어 대사: 모델 자동 번역 신뢰도가 낮으므로 한국어 등 발화할 목표 언어 원문 그대로 큰따옴표 안에 작성한다.
   - 발화 톤: 속도, 음량, 군말, 시선 등 말투를 구체 지정한다.
2. **폴리 전용 vs 앰비언트 전용**:
   - 매크로/제품 샷(폴리 전용): 모든 접촉 순간에 효과음을 1:1 시각 매칭하고 끝에 `"No speech, no music."` 명시.
   - 풍경/공간 샷(앰비언트 전용): 시각 이벤트와 환경음을 시각 매칭하고 끝에 `"No speech, no music, no foley close to the camera."` 명시.
3. **음악과 무음**:
   - 음악 사용 시 악기, 장르, BPM, 음량 관계(`always kept low in the mix under the foley/voiceover`) 명시.
   - 음악 불필요 시 `"No music."` 명시, 완전 무음은 `--generate_audio false` 지정.

## 4. 멀티모달 레퍼런스와 프레임 제어

### 패턴 A: 인물/제품 이미지 레퍼런스와 `LABEL LOCK`

- 같은 의상과 비슷한 조명의 다각도 세트(정면, 3/4 측면, 전신)를 넣는다.
- `ACTIVE REFERENCES`에서 이미지별 역할(얼굴/헤어, 의상, 체형, 제품 형태/라벨)을 나누고 `"The references set identity only, not the location, light or camera"`로 배경과 조명을 배제한다. 제품 오빗은 시작/종료 구도를 특정 레퍼런스 각도(`as in image 2` -> `as in image 3`)로 고정한다.
- **`LABEL LOCK`**: 로고/라벨 왜곡 방지를 위해 `"whenever the label is in frame, its text and logo stay sharp, correctly spelled, in the same font, size and position as in the references; when it turns away it foreshortens like flat printed paper on glass and never warps, swims or changes"`를 명시한다.

### 패턴 B: 비디오 카메라 궤적(`Video 1`) + 오디오 비트 동기화(`Audio 1`)

- `Video 1`: 카메라 경로, 높이, 속도, 타이밍만 복사하고 피사체/배경/색/조명은 복사 금지 명시.
- `Audio 1`: `"Audio 1 is the soundtrack: use the uploaded music as it is from 0.0s to the end; add no other music, no sound effects and no voices."`로 고정.
- **BPM 비트(`RHYTHM`)**: `60 / BPM`으로 1박자 간격(예: 96 BPM -> 0.625초)과 드롭 시각을 계산해 프롬프트에 직접 기재한다.

### 패턴 C: 시작+종료 프레임 전환과 시네마그래프

- **시작+종료 프레임(`--start-image` + `--end-image`)**: 고정 건축물/사물 위치를 잠그고, 사라지는 인물이 증발하지 않도록 인물별 실제 물리적 퇴장 경로와 시간(문 열고 퇴장, 프레임 밖 이동)을 지정한다.
- **정지 이미지 시네마그래프(`--start-image` 단독)**: 프롬프트를 **`WHAT MOVES`**(움직일 요소와 위상/시각)와 **`WHAT STAYS STILL`**(고정 배경, 얼굴/의상, 새 인물/사물 금지) 두 블록으로 양분한다.

## 5. 15~30초 긴 클립 구성

매크로 인서트는 1초 남짓에 동작 1개, 메인 샷은 최소 3초 이상 배정한다.

| 클립 길이 | 적정 액션 | 적정 대사 단어 | 권장 구성 |
|---|---|---|---|
| **4~10초** | 연속 동작 1개 | 최대 약 10단어 | 고정 카메라 또는 단일 무브 (또는 비트 매크로 멀티컷) |
| **10~15초** | 연결 동작 1~2개 | 약 8~16단어 | 단일 카메라 무브 또는 시간 지정 컷 2~3개 |
| **15~30초** | 동작 3~4개 | 약 15~40단어 | 3~4샷 Timed Shot List 또는 와이프 활용 30초 단일 연속 테이크 |

### 방식 1: 시간 지정 샷 리스트 (Timed Shot List)

1. 최상단에 공통 `Setting`, `Characters`, `Music`(BPM 포함)을 1회만 선언한다(음악을 공통 선언하지 않으면 컷마다 끊김).
2. 2인 대화는 180도 법칙과 좌우 좌표 고정(`A always on LEFT, x 25% to 38%`, `B always on RIGHT, x 58% to 70%`) 및 `"the camera never crosses the line between them"`을 `POSITIVE LOCKS`에 넣는다.
3. 각 샷(`SHOT 1 (0.0s to 8.3s), WIDE`, `SHOT 2 ..., HARD CUT`)마다 시간, 프레이밍/단일 무브, 단일 액션, 따옴표 대사, 폴리를 적는다(동작 연결은 `Cut on action`, 시점/비트 전환은 `HARD CUT`).

### 방식 2: 30초 단일 연속 테이크 (와이프 전환)

1. 카메라를 내부에 고정해 단일 느린 무브만 수행하고, 주인공과 창문 등의 화면 좌우 앵커를 고정한다.
2. `CHANGES INSIDE THE SINGLE TAKE`에서 전경 사물(나무줄기, 기둥, 건물 모서리)이 창을 가로지르는 와이프 순간마다 배경/계절, 얼굴 조명, 계절별 효과음이 함께 바뀌도록 시간 구간을 배정한다.

## 6. 제출 전 점검표 (6대 실수와 4대 한계)

**피해야 할 6대 실수**:
1. 무관한 여러 사건 나열 -> 클립 길이에 맞는 단일 연속 동작으로 축약.
2. 대사 간접 서술 -> 화자, 시각, 큰따옴표 직접 인용으로 변경.
3. 복수 카메라 무브 혼합 -> 샷당 단일 프레이밍, 단일 무브.
4. 추상적 조명 어휘("시네마틱") -> 광원 종류, 입사 방향, 색온도, 그림자 명시.
5. 사운드 지시 누락 -> 모든 음원 명명 또는 `"No music."` / `--generate_audio false`.
6. 의상/조명이 다른 레퍼런스 혼합 -> 일관된 다각도 세트 사용, 배경/조명 배제 선언.

**모델 4대 한계와 우회**:
1. 아주 빠른 액션: 4~6초로 짧게 잡고 카메라 고정, 동작 시작/종료 시각을 좁혀 지정.
2. 2D 애니메이션 중원거리 샷: 클로즈업/미디엄 클로즈업 위주 구성 + `WHAT MOVES`/`WHAT STAYS STILL` 분리.
3. 복잡한 사운드스케이프: 핵심 레이어 3~4개만 크기순 배치.
4. 자동 보완/자동 번역 약화: 동선과 타이밍을 빠짐없이 적고 대사는 목표 언어로 직접 작성.
