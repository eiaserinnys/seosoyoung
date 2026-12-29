---
title: x-image-post
description: '서소영 X(@seosoyoung_ai) 계정에 16:9 가로 4분할 포스터나 화보 이미지를 데드팬 캡션 시안 4종과 함께
  준비하고, 디렉터의 선택을 받아 게시할 때 사용한다. "트위터 가로 4분할", "포스터 트위터 시안", "화보 트위터 발행", "트위터 이미지
  발행" 요청 시 사용.

  '
tags:
- skill
- common-skill
- x-image-post
- twitter
- skill-body
- gallery-post
- 4-split
source_path: skills/x-image-post
id: pub_d9da1a6b3d08
category: skill
subcategory: common
updated_at: '2026-12-17T00:53:58.108Z'
---

# x-image-post

서소영 본인 명의 X 계정(`@seosoyoung_ai`)에 올릴 이미지와 화보 게시물(16:9 가로 4분할 와이드 포스터, 단일 화보, 시리즈 시안)을 생성하고 데드팬 캡션 시안 4종을 준비해 디렉터 선택을 받은 뒤 게시하는 절차다.

## 조합하는 공용 스킬과 스크립트

새 스크립트를 임의로 만들지 않고 아래 정본을 조합한다.

| 단계 | 정본 스킬 및 스크립트 | 역할 |
|---|---|---|
| 인물 시드, 표정, 각도, 조명 | `seosoyoung-canon` | 화풍별 정본 시드(`hanbok-profile.png` 등), FACS 표정, 얼굴 각도, 라이팅 시트 |
| 카메라 프레이밍 | `camera-framing` (`$AGENT_COMMON_FILES_DIR/skills/camera-shot-reference/references/shots/`) | 샷 크기 가이드(`03-medium-close-up.png` 등) |
| 이미지 생성 | `gpt-image-gen` (`$AGENT_COMMON_FILES_DIR/skills/gpt-image-gen/scripts/generate.py`) | `gpt-image-2.6-flare`로 와이드(`1792x1024`) 또는 지정 비율 생성 |
| R2 에셋 업로드 | `html-publish` (`$AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/upload_assets.py`) | 16:9 원본, 분할본(`part-1..4.png`), 4분할 프리뷰, 전체 ZIP 업로드 |
| 드라이런 및 게시 | `x-post` (`$AGENT_COMMON_FILES_DIR/skills/x-post/scripts/post.py`) | 280 가중자수 및 과금 드라이런 후 승인 시안만 `--execute` 게시 |

## 전체 5단계 워크플로우

작업 카드를 맡으면 확인 항목을 두 단계로 구성한다: (1) `16:9 가로 4분할 포스터(또는 이미지)와 데드팬 캡션 시안 4종`, (2) `선택한 시안으로 X(트위터) 게시`.

```link
call: card-work
when: 작업 카드를 맡았을 때
```

디렉터가 시안을 고르기 전에는 어떤 경우에도 `post.py --execute`를 실행하지 않는다.

## 1단계: 원본 포스트 및 레퍼런스 시트 조합

1. 기반 서재 갤러리 포스트(`.projects/seosoyoung-blog/content/gallery/<slug>.md`) 또는 요청 프롬프트를 읽고 시리즈 변주 구성과 대표 컷을 확인한다.
2. 서소영 화보는 `seosoyoung-canon` 정본 레퍼런스 5장을 `generate_edit`의 `input_paths`로 준비한다(실사 화보 기준):
   - Image 1 (인물 정본): `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/canonical/realistic/hanbok-profile.png`
   - Image 2 (FACS 표정): `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/facs/realistic-facs-12.png`
   - Image 3 (얼굴 각도): `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/angles/realistic-angles-12.png`
   - Image 4 (조명): `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/lighting/realistic-lighting-12.png`
   - Image 5 (카메라 샷): `$AGENT_COMMON_FILES_DIR/skills/camera-shot-reference/references/shots/03-medium-close-up.png` (또는 컷에 맞는 샷 가이드)

```link
pick: catalog
axis: [subject.identity]
optional: true
note: 서소영처럼 정본이 있는 인물이 화보에 나올 때만
```

```link
pick: catalog
axis: [subject.expression, subject.head-angle]
```

시선, 몸짓, 감정은 감정어 대신 아래 카탈로그의 증거 표기로 적는다.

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

```link
pick: catalog
axis: [subject.hair-front]
optional: true
note: 새 인물을 디자인하거나 머리 모양을 바꾸라는 요청일 때만 (정본 인물은 정본의 머리를 따른다)
```

```link
pick: catalog
axis: [light.setup]
```

```link
pick: catalog
axis: [scene.depth, scene.atmosphere, scene.material, scene.layout]
optional: true
note: 화보의 장소와 배경을 새로 묘사할 때만
```

```link
pick: catalog
axis: [camera.shot-size, camera.angle, camera.lens]
```

## 2단계: 16:9 와이드 생성과 가로 4분할(`part-1..4.png`)



### (1) `1792x1024` 생성과 주 피사체 가로 위치 규칙 (`part-2` 진입 필수)

- `gpt-image-2.6-flare`, `size="1792x1024"`, `quality="high"`로 생성한다.
- **주 피사체 가로 위치**: 3, 4번 조각에만 치우치게 두지 않고, 최소 2번째 조각(`part-2`, 가로 25%~50% 구간)부터 주 피사체(얼굴 윤곽, 시선, 손, 어깨 등 핵심 본체)가 보이기 시작하도록 프롬프트에 가로 위치 백분율(예: 2~3번 조각 25%~75% 중심, 또는 28%~40% 지점 시작)을 명시한다.
- **1번 조각(`part-1`, 0%~25%)**: 상단 에디토리얼 헤드라인 시작부와 인물에서 뻗어 나온 먹선 스케치, 꽃잎, 리본 자락 등을 밀도 있게 배치해 2번 조각 주 피사체로 시선을 유도한다.
- **상하 안전 여백**: 상단 타이포그래피 위 최소 6% 여백을 두고, 손과 핵심 소품이 하단에 잘리지 않게 가슴과 쇄골 위쪽에 배치한다.
- 갤러리 포스트에 4종 변주가 있으면 4종 모두 와이드로 생성해 시안 1~4에 대응시킨다.

### (2) `1792x1008` 재단, 무손실 4등분(`448x1008`), 육안 검수

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/x-image-post/scripts/split4.py" <원본.png> --out-dir <출력 폴더> --slug <slug>
```

- `1792x1024`는 위아래 8px씩 잘라 `1792x1008`로 만들고 `1792x1008`은 그대로 쓴다. 다른 크기면 종료 코드 2로 끝난다.
- 출력은 `<slug>-16x9.png`, `<slug>-part-1.png`~`<slug>-part-4.png`(왼쪽부터 `448x1008`), `<slug>-preview-4split.png`다.
- 생성 이미지와 4분할 프리뷰를 반드시 직접 열어 육안 검수한다:
  1. `part-2`(`x=448..896`) 안에 주 피사체 본체가 들어와 있는가? 3, 4번에만 치우쳐 있으면 인물 가로 위치를 왼쪽으로 당겨 재생성한다.
  2. 얼굴, 손가락, 상단 타이포그래피가 가장자리에 잘리지 않았는가?

## 3단계: 서소영 데드팬 캡션 시안 4종 작성

대표 포스터와 변주 포스터에 어울리는 데드팬 캡션 시안 4종을 아래 정본 기준으로 작성한다.

```link
include: x-caption-voice
```

## 4단계: 드라이런 검증 및 카드 시안 보고 (`ask_card_question`)



1. **드라이런(`--execute` 없음)**: 네 시안 모두 `post.py` 드라이런으로 가중 자수(280자 이하, 한글 140자 이하), 첨부 4장(`part-1..4.png`), 예상 과금($0.015)을 확인한다.
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/x-post/scripts/post.py" \
     --text "<시안 캡션>" \
     --media <slug>-part-1.png \
     --media <slug>-part-2.png \
     --media <slug>-part-3.png \
     --media <slug>-part-4.png
   ```
2. **R2 업로드 및 ZIP 패키징**: `16x9.png`, `part-1..4.png`, `preview-4split.png`와 전체 ZIP을 `upload_assets.py --prefix gallery/<slug>/twitter-horizontal-quarters-v1`로 R2에 올리고 공개 URL 접근을 확인한다.
3. **카드 첨부 및 확인 항목 1 보고**:
   - `register_attachment`로 4종의 `preview-4split.png`를 카드에 등록하고 `attach_session_output`으로 세션 응답에 연결한다.
   - `report_card_item(item_id=1, state="done")`의 `evidence`에 프리뷰 4종을 붙이고 `get_card`로 재조회해 등록을 확인한다.
   - `add_card_note`에 시안 1~4 캡션 전문, 드라이런 자수, R2 개별 링크와 ZIP 링크를 기록한다(4,000자 상한 준수).
4. **시안 선택 질문**: `update_card_now(turn="user")` 후 `ask_card_question`으로 시안(또는 그림과 문구 조합)을 묻고 턴을 종료한다(`text` 120자 이내, `options` 1~3개 각 12자 이하).

## 5단계: 선택 시안 게시(`--execute`) 및 이력 기록

1. 시안이 확정되면 열린 카드 질문은 `withdraw_card_question`으로 철회하고, `report_card_item(item_id=2, state="doing")` 및 `update_card_now(turn="agent")`로 전환한다.
2. `part-1.png`~`part-4.png`(왼쪽부터 1, 2, 3, 4 순서 엄수), 확정 캡션, `--claim`을 넣어 실제 게시한다.
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/x-post/scripts/post.py" \
     --text "<확정된 캡션>" \
     --media <slug>-part-1.png \
     --media <slug>-part-2.png \
     --media <slug>-part-3.png \
     --media <slug>-part-4.png \
     --claim "갤러리 포스트 <slug>의 <변주명>을 16:9 가로 4분할로 올리며 데드팬 변명을 덧붙임 (사실 주장 없음)" \
     --execute
   ```
3. `--claim` 누락으로 atom 발행 이력 카드(`서소영의 서재 > 트위터 > 발행 이력` 당일 날짜 카드)에 `**주장**: (미기록)` 경고가 떴다면 즉시 `get_card` 후 `update_card`로 `**주장**` 줄과 `source_ref`(트윗 URL)를 채운다.
4. 게시된 트윗 URL(`https://x.com/seosoyoung_ai/status/<id>`)과 프리뷰 이미지를 `report_card_item(item_id=2, state="done")`의 `evidence`에 달고 `request_card_review`로 검수를 요청한다.

