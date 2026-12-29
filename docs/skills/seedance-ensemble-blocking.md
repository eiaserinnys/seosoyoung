---
title: seedance-ensemble-blocking
description: '여러 인물이 한 공간에 있고 카메라가 그 사이를 움직이는 AI 영상에서 인물 번호표, 부감도, 백모 예행으로 신원, 공간,
  카메라 동선을 잠그고, 프롬프트를 세계 관계, 신원 매핑, 지금 샷 시간 코드로 나눠 좌표 충돌을 막는다(Foyege 제5강, 제6강, Blender
  백모 강좌). 다인 원테이크, 군상 대화, 인물이 자꾸 자리를 바꾸는 문제를 다룰 때 사용한다. 한두 사람의 연기 비트는 seedance-acting-prompt가
  맡는다.

  '
tags:
- skill
- common-skill
- seedance-ensemble-blocking
- skill-body
source_path: skills/seedance-ensemble-blocking
id: pub_b8f5d71adba7
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:28.621Z'
---

# seedance-ensemble-blocking

3~6인의 인물이 한 공간에 있고 카메라가 이동하며 차례로 드러내는 AI 영상에서 신원, 공간, 카메라 동선을 순차적으로 잠그고 프롬프트를 3계층으로 분리하는 절차다. API 호출과 접촉판 검증은 `seedance-video-gen`을 따른다.

```link
call: seedance-video-gen
when: 잠금 자료와 프롬프트가 나와 실제로 생성하고 검증할 때 (아직 읽지 않았으면)
```

## 1. 적용 범위

- **사용**: 카메라 이동으로 인물을 차례로 드러내는 원테이크, 3인 이상 고정 자리 군상 장면, 정확한 경로/가림/소품 건넴 장면, 분리 생성한 두 구간을 동일 공간으로 연결할 때.
- **미사용**: 1~2인 근경 대화, 단순 고개 돌리기, 일반 컷 연결(다중 참조 + 프롬프트로 충분).
- 시간 코드 내 대사, 말 끊김, 감정 곡선은 `seedance-acting-prompt`를, 카메라 용어는 `camera-motion`을, 공간/재질/대기는 `scene-space` 카탈로그를 쓴다.

```link
call: seedance-acting-prompt
when: 시간 코드 안의 대사, 끼어들기, 감정 변화를 비트로 채울 때
```

## 2. 잠금 순서: 신원 -> 공간 -> 카메라 -> 대사

롱테이크는 앞 단계 오차가 누적되므로 신원 -> 공간 -> 카메라 경로를 먼저 고정하고 복잡한 대사는 마지막에 넣는다.

## 3. 첫째 잠금: 인물 번호표

- 인물별 정면도(옆모습 필요 시 측면도 추가, 동일인 확인)를 준비하고 `C1`~`C6` 번호를 부여한다.
- 업로드 순서와 명시적으로 묶는다(`C1 = @Image1`, `C2 = @Image2`). 부감도, 샷표, 프롬프트에서 번호를 통일하고 장면 도중 번호 변경이나 재할당을 금지한다(중복/누락/오매핑 사전 점검).
- 매핑 후에는 번호만 쓰고 외모를 반복 묘사하지 않는다.

## 4. 둘째 잠금: 부감도

방 경계, 주요 출입구, 큰 가구, 인물 노드를 위에서 본 배치도 1장에 표기한다(번호 글자 또렷하게, 유사 소도형 뭉침 금지). 장면 그림(외관/재질), 부감도(관계), 백모 예행(경로) 세 자료의 구조가 일치해야 한다.

| 확인 관계 | 후속 샷 영향 |
|---|---|
| 인물 간 사이 가구 | 어깨 너머 시야 성립 여부 |
| 인물별 소속 가구/노드 | 카메라 회전 후 위치 근거 유지 |
| 카메라 통로 | 탁자/인물 관통 방지 |
| 출입구와 방 경계 | 카메라 이동 시 미정의 공간 생성 방지 |

초기 공간 관계는 한 번만 선언하고 뒤의 시간 코드에서 방 전체를 반복 소개하지 않는다.

## 5. 셋째 잠금: 백모 예행 영상

Blender, UE5, 3D 감독대 등으로 단순 모형 공간에서 카메라를 먼저 돌려 예행 렌더 영상(3D 프로젝트 파일이 아닌 재생 가능 영상)을 뽑는다. 생성 길이와 화면비를 예행과 맞춘다.

- **장면 모형**: 고정 장면 그림이 있으면 그 깊이와 밀도에 맞춰 윤곽과 가림 구조(문틀, 계단, 기둥)만 세운다(표면 질감/얼룩 제외). 그림에 없지만 카메라가 진입할 구역은 글로 보충한다.
- **인물 모형 선택**:
  - 자리/대략 이동: 원기둥 등 단순 모형(위치, 경로, 진입 시각)
  - 특정 자세: 팔다리 구분 인체형(관절/몸통 관계)
  - 정밀 동작: 리깅 연속 동작(던지고 받기, 접촉, 핵심 시각)
  - 단순 모형에 빽빽한 동작을 넣으면 생성 인물이 뻣뻣해지므로 일반 걸음/손짓은 여지를 남긴다.
- **배치와 점검**: 인물 경로(출발, 꺾임, 끝, 도착 시각)를 먼저 정한 뒤 카메라 경로를 놓는다. 시작/중간/끝 3정지점과 전체 이동에서 벽 관통, 자리 튐, 가림 변화를 점검한다. 수정 지시는 `시각 + 대상 + 목표`로 구체화한다(예: `00:03-00:05에 C2가 가려짐. 카메라만 수정`).
- 예행이 핵심 인물을 못 찍으면 프롬프트로 덮지 말고 예행부터 고친다. 연속 두 구간은 같은 3D 타임라인에 이어 배치한 뒤 분할 출력한다(Seedance 1회 최대 30초).
- **Seedance 입력**: 백모 영상은 `reference_video`, 인물/부감도/장면 그림은 `reference_image`로 입력한다(`first_frame` 사용 금지; 실사 인물 차단 시 `seedance-video-gen` 우회 적용).

## 6. 프롬프트 3계층 분리

전역에 자리, 자세, 화면 좌우를 한꺼번에 적으면 공간 좌표가 충돌해 인물이 자리를 바꾼다. 층마다 한 질문에만 답한다.

| 층 | 역할 | 내용 |
|---|---|---|
| 세계 관계 (부감도) | 방 안 배치 | 가구, 인물 노드, 인접, 가림, 통로 |
| 신원 매핑 | 번호-이미지 연결 | `C1 = @Image1`, `C2 = @Image2` |
| 샷 시간 코드 | 현재 카메라 화면 | 지금 화면 좌우/앞뒤, 몸 방향, 시선, 동작, 말 상대 |

분리 예: 「C2는 그림 2(신원) / 책상 옆(부감도) / 화면 좌하단 깊은 곳(시간 코드) / 허리를 모서리에 기대고 한 손을 짚음(진입 구간 연기 및 끝 상태)」.
백모의 기하 인물은 실제 인물로 대체하라고 명시해 회색 겉모습 전이를 막는다.

## 7. 시간 코드 작성 규칙

시간 코드에는 현재 샷의 새 정보만 적는다.

- **방향 기준 명시**: 좌우/앞뒤는 반드시 기준(부감도 / 현재 카메라 화면 / 인물 간 관계) 중 하나를 밝힌다. 화면 좌우는 카메라 상태가 확정된 구간에서만 쓴다.
- **3요소 분리**: 자리, 몸의 방향, 시선은 따로 적는다.
- **정반대 샷(Shot-Reverse-Shot)**: 관계와 화면 방향을 함께 적고 대화 축선 한쪽을 유지한다(예: C2 중근경 + 좌하단 C1 흐린 어깨 전경 + C2->C1 시선 <-> C1 중근경 + 우하단 C2 어깨 전경 + C1->C2 시선).
- **동작 사슬과 건넴**: 백모가 못 보여 주는 물리 상호작용은 연속 동작 사슬로 분해한다(예: 건넴 = 손 떠남 -> 날아감 -> 손 뻗음 -> 닿음 -> 쥠).
- **국소 변화 vs 대이동**: 일어서기/고개 돌리기 등은 끝 상태와 함께 적고, 방을 가로질러 이동하는 대이동은 앞 구간 끝 상태에서 새 공간 구간(새 부감도/경로, 번호와 의상/소품 유지)으로 나눈다.

## 8. 선행 시험과 역추적

본 생성 전 3~5초 무대사 시험(문제를 드러내는 카메라 이동/전환 포함)으로 4가지를 확인한다: ① 신원 오인, ② 인물-가구 관계 변동, ③ 카메라 이동 후 인원 증감(가림/프레임 아웃은 정상), ④ 정반대 샷 좌우와 맞시선.

가장 먼저 발생한 오류 1개부터 수정한다(후속 증상 동시 패치 금지).

| 오류 시점/증상 | 점검 대상 |
|---|---|
| 첫 프레임부터 자리/신원 오류 | 부감도 선명도, C 번호-이미지 매핑 |
| 카메라 이동 후 흐트러짐 | 백모 경로 합리성, 시간 코드 내 전역 자리 중복 기재 |
| 백모에서 벽 관통/자리 튐 | 3D 프로젝트 공간/경로/카메라 |
| 위치는 맞는데 인물 뻣뻣함 | 동작 프롬프트의 힘/동작 사슬 |
| 자리는 맞는데 맞시선/정반대 샷 붕괴 | 몸 방향, 시선, 화면 좌우, 대화 축선 |
| 동작 후 제자리 복귀 실패 | 동작 시작/끝 상태, 새 공간 구간 분리 필요 여부 |
| 신원/소품 바뀜 | 자산 매핑, 소품 이동 시각 |

## 9. 구간 일부 수리

Seedance 기본 모드에는 구간 부분 재생성이 없으므로 짧은 구간을 재생성해 편집으로 잇는다. 부분 수리 지원 도구 사용 시 시작 상태, 수정 항목, 끝 상태 3가지를 모두 명시하고 기존 인물 관계와 카메라 움직임 유지 지시를 붙인다.

## 10. 영문 API 프롬프트 틀과 최종 검증

API 프롬프트는 영어로 쓰고 대사만 립싱크 언어로 따옴표에 넣는다(모든 프레임에 전원을 억지로 넣지 않는다).

```text
[Previz reference]
@Video1 is a white-model previz. Follow only its camera path, viewing order, pacing and the relative positions of the people. One continuous take, no added cuts. Must happen exactly: <the action or event that cannot be skipped>. Replace the simple models with the characters and set below; do not keep the grey model look.

[World relation]
@Image7 is the top-down blocking plan and the initial spatial basis of this segment: people nodes, furniture, adjacency and walkable areas follow it. @Image8 shows the set's materials and look; its layout matches the plan.

[Identity mapping]
C1 = @Image1; C2 = @Image2; C3 = @Image3; C4 = @Image4; C5 = @Image5; C6 = @Image6. IDs never change with screen left or right.

[Camera and light]
<environment, era and time>, <look>. Exposure, skin tone and shadows stay continuous as people pass through different light zones.

[Character state]
C1 wants <goal> and is holding back <emotion or action>. C2 wants <another goal> and reacts to C1's <trigger line or action>. The others keep their own background reactions; no synchronized acting.

[Timecode]
<00:00-00:03.20>: camera <low, near C1's feet, rising slowly along her body>. C1 stays at her initial node and finishes <current action>.
<00:03.20-00:10.50>: camera <passes over C1's right shoulder> and reveals C2 by the desk. C2 is <deep on the right of the current frame>, body turned toward C1, one hand on the desk edge; his eyes sweep the room, then return to C1. <exact line>. Ends with <position, pose, gaze, camera state> to carry into the next segment.
Each segment describes only the current frame and what is new; do not re-arrange the room already set by the plan.
```

접촉판 검증 순서: 신원 -> 자리/가구 관계 -> 카메라 드러냄 순서 -> 대화 시선. 이 넷이 선 뒤에 연기와 질감을 다듬고, 번호표/부감도/예행 파일/시간 코드/오류 기록을 묶어 보관한다.

