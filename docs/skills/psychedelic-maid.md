---
title: psychedelic-maid
description: '사이키델릭 메이드 캐릭터 일러스트를 선화 우선 5단계 워크플로우로 제작한다(포즈는 레퍼런스로 옮기지 않고 선화로 빚는다).
  이 캐릭터의 새 컷, 시리즈 요청 시 사용. 다른 캐릭터는 gallery-post 일반 흐름.

  '
tags: []
source_path: skills/psychedelic-maid
id: pub_c40b19ebd4c1
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:29.429Z'
---

# psychedelic-maid

사이키델릭 메이드 시리즈 일러스트를 5단계 파이프라인(0단계 금지 -> 9컷 선화 시안 시트 -> 1컷 선택 및 클로즈업 강화 -> 역할 분리 컬러화 -> 선택적 광학 마감)으로 생성한다.

## 1. 캐릭터 정체성 및 직교 카탈로그 조합

캐릭터 외형과 3종 역할 분리 레퍼런스(`maid-character-sheet.png`, `maid-mood-color.png`, `maid-eyes-ref.png`) 정본:

```link
include: psychedelic-maid-canon
```

표정과 고개 각도(FACS AU 코드와 회전 구문):

```link
pick: catalog
axis: [subject.expression, subject.head-angle]
```

시선, 몸짓, 감정 증거 표기:

```link
pick: catalog
axis: [subject.gaze, subject.gesture]
optional: true
note: 인물의 시선 방향이나 손과 상체의 동작이 장면을 좌우할 때만
```

```link
pick: catalog
axis: [subject.emotion]
optional: true
note: 감정을 감정어 대신 얼굴과 몸의 증거로 그려야 할 때만
```

1단계 9컷 선화 시안용 카메라 샷/앵글/렌즈:

```link
pick: catalog
axis: [camera.shot-size, camera.angle, camera.lens]
```

광원 방향 용어:

```link
pick: catalog
axis: [light.setup]
```

배경이 모티프 패턴이 아니라 실제 장소(다실, 복도, 정원)일 때만:

```link
pick: catalog
axis: [scene.depth, scene.atmosphere, scene.material, scene.layout]
optional: true
note: 배경에 실제 장소가 나올 때만 (모티프 패턴 배경이면 빼도 된다)
```

## 2. 5단계 워크플로우

### 0단계 (금지): 컬러 직행 포즈 전이

시도하지 않는다. 시드 컷의 인물/헤어/색감을 유지한 채 별도 reference의 포즈만 옮기려는 시도는 포즈 골격 추출 실패로 무너진다. 이런 요청은 즉시 1단계 9컷 선화 시트로 우회한다.

### 1단계: 9컷 선화 시안 시트

- 프롬프트 템플릿: `prompts/9grid_lineart.txt`
- 입력: `inputs/maid-character-sheet.png` + 컷별 카메라 의도 변주 키워드(`camera-framing` 영문 표기; 선화 구도 이미지 투입 금지) + 선택 축(직무/소품, 인상 톤).
- 산출: 9컷 선화 시안 시트 1장(`1024x1024` 또는 `1536x1536`), 얼굴은 십자 표시로 포즈와 구도만 명료하게 제시.

### 2단계: 1컷 선택 + 클로즈업 강화 + 모티프 정리

- 프롬프트 템플릿: `prompts/refine_closeup.txt`
- 입력: 작가가 채택한 9컷 중 1컷 잘라낸 선화(또는 시트 전체 + 컷 번호 명시) + 강화 방향(클로즈업/광각 왜곡 강화, 산만한 배경 모티프 제거).
- 산출: **선화 정본 1장**(`1024x1024`, 포즈/구도/카메라 의도 고정).

### 3단계: 역할 분리 컬러화

- 프롬프트 템플릿: `prompts/colorize_with_refs.txt`
- 첨부 3장 순서(고정):
  1. 포즈/구도 정본 (2단계 산출물 또는 1단계 채택 선화)
  2. 인물/색감 reference (`inputs/maid-mood-color.png`)
  3. 눈 정본 (`inputs/maid-eyes-ref.png`, 눈 색과 동심원 고리 유지, `psychedelic-maid-canon` 「눈」)
- 텍스트: 첫 번째 포즈/구도에 두 번째 인물/색감과 세 번째 눈 정본을 적용 + 추가 디테일(표정, 눈 묘사).
- 산출: 컬러 채택본 1장(`1024x1024`).

### 4단계: 광학 마감 (선택)

- 프롬프트 템플릿: `prompts/apply_optics.txt`
- 3가지 변형 중 선택해 최종 cover 1장 산출:
  1. **광각 강화 + 인물 디테일**: 얼굴 근접과 광각 왜곡 강조(가장 안전).
  2. **소도구 컬러 동조**: 찻잔/주전자 포인트 컬러 동조(시각 분산 위험 있어 드롭 가능성 전제).
  3. **도어 렌즈 광학 효과**: 흐림 + 색수차 + 비네팅으로 광각 왜곡에 서사적 시선 부여.

## 3. gallery-post 협업과 운영 원칙

```link
call: gallery-post
when: 채택본과 라운드 시안이 모여 making-of 모드로 발행할 때
```

- 발행 흐름: 5단계 산출물과 라운드 시안을 R2에 보존하고, 채택본을 cover로, 라운드 시안을 본문 figure 그리드로 노출하는 making-of 모드로 발행한다.
- slug 규칙: 본 cover `psychedelic-maid-v{N}`, 라운드 시안 `psychedelic-maid-v{N}-r{stage}` (`stage=1..4`).
- 운영 원칙:
  - 포즈 reference 직행 전이 금지.
  - 9컷 시트 중 채택은 반드시 작가가 선택(자동 채택 금지).
  - 색감 정본은 `inputs/maid-mood-color.png`이며 `color-palette` 100선으로 대체하지 않는다(빛 방향만 `lighting-setup` 사용).
  - 캐릭터 시트나 색감 reference가 갱신되면 `inputs/` 해당 파일을 교체한다.

