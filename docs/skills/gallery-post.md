---
title: gallery-post
description: '서재 블로그 /gallery/에 gpt-image-2 이미지 카드를 발행한다 — 생성→R2 업로드→Hugo 포스트, 단일
  cover와 making-of 모두. "이 트윗 스크랩해줘", "갤러리에 추가", "시안 N개", "제작기로 발행" 요청 시 사용. 아티클 커버는
  insight-article, 발행 없는 1장은 gpt-image-gen.

  '
tags:
- skill
- common-skill
- gallery-post
- skill-body
source_path: skills/gallery-post
id: pub_bab16ef6c844
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:35.265Z'
---

# gallery-post

서재 블로그 `/gallery/` 섹션에 **프롬프트 + 이미지** 카드를 발행한다. 단일 cover 발행, 외부 프롬프트 스크랩 발행("이 프롬프트/트윗 스크랩해줘"), 다회차 시안 라운드 making-of 발행을 모두 다룬다. `gpt-image-gen`을 단독으로 부르고 pages 인덱스에 시안을 올리지 않는다.

Do NOT use for:
- 인사이트 아티클과 다이제스트 포스트의 커버 이미지 생성(`blog-images` 「커버와 OG 이미지」)
- 블로그에 게시하지 않는 단순 이미지 한 장 생성(`gpt-image-gen` CLI 직접 호출)

## worktree 쓰기 계약

`.projects/{리포}` base는 공유 읽기 전용 체크아웃이다. 포스트를 쓰기 전에 전용 worktree를 만들고 모든 쓰기 명령에 `--blog-root "$BLOG_WT"`를 넘긴다(미지정하거나 공유 base를 넘기면 즉시 실패, 포스트를 쓰지 않는 preview 모드는 root 없이 실행 가능).

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" create seosoyoung-blog {브랜치}
BLOG_WT=".projects/seosoyoung-blog--{브랜치-슬러그}"
```

커밋과 푸시는 작업 브랜치와 PR까지만 수행하며 `main` 직접 푸시, self-merge, worktree 정리는 하지 않는다.

## 두 가지 모드

- **모드 A (생성, text-to-image)**: `/v1/images/generations` 호출. 프롬프트 텍스트만 입력.
- **모드 B (변환, image-to-image)**: `/v1/images/edits` 호출. `--input-image PATH` 지정.
  - 탐색 순서: (1) 절대경로면 그대로 사용, (2) 짧은 이름이면 `$AGENT_COMMON_FILES_DIR/skills/gallery-post/inputs/{name}`(정본)에서 탐색, (3) 없으면 원본 사진 폴더에서 찾아 `inputs/`로 자동 복사.
  - 파일명에 공백, 한글, 괄호가 있으면 bash 호출 시 따옴표로 감싼다.

## 입력 처리

1. **프롬프트 텍스트 직접 전달**: 멀티라인 원문을 그대로 사용.
2. **트윗이나 웹 URL 전달**: `web-fetch`로 프롬프트 추출(X는 `fetch_thread.py`, 일반 URL은 `main.py`).
   - `[DESTINATION]`, `[CITY]` 같은 변수가 있으면 사용자에게 값을 확인하고, 위임받으면 맥락과 서소영 정체성에 맞춰 결정한다.
   - 변환 지시문이면 모드 B로 진행하며 사용할 input 파일을 확인한다.

## 인물과 장소 참조 규칙

요청이나 프롬프트에 **"서소영"**, **"클로이스터몽트"** 같은 고유명사가 있으면 텍스트로 새로 그리지 않고 반드시 `inputs/` 시드를 사용한 image-to-image(모드 B)로 진행한다.

- 매칭: "서소영" -> 기본 `서소영 (포트레이트).png`, "클로이스터몽트" / `Cloistermont` -> `Cloistermont.png` 계열, 그 외 `inputs/`의 동명 시드 우선.

| 서소영 시드 | 사용 시점 |
|---|---|
| `서소영 (포트레이트).png` | 기본값. 일러스트 상반신, 포트레이트 |
| `서소영 (도서관).png` | 도서관, 실내, 독서, 학습 풍경형 |
| `서소영 (실사, 포트레이트).png` | 실사 상반신, 포트레이트 |
| `서소영 (실사).png` | 실사 전신, 환경 포함 |
| `서소영 (스크랩북 베이스).png` | 콜라주, 스크랩북 변환 베이스 |
| `서소영.png` | 풀바디, 환경 포함 일러스트 |

화풍별 정본 시드(일러스트, 실사, 선화, PAS)와 고정 외형은 `seosoyoung-canon`이 정본이다. PAS 화풍 시드는 `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/canonical/pas/` 절대경로로 넣는다. 적합한 시드가 모호하면 사용자에게 짧게 확인한다.

```link
pick: catalog
axis: [subject.identity]
optional: true
note: 서소영처럼 정본이 있는 인물을 시드로 쓸 때만
```

### 헤어스타일과 외형 충돌 처리

시드를 쓰는 순간 **헤어스타일과 시드 고유 외형은 시드 이미지를 정본으로 따른다.** 장소 시드(클로이스터몽트 등)에도 동일하게 적용한다.

- 시드와 충돌하는 헤어스타일 지정(`short bob`, `long blonde hair`, `포니테일` 등)은 제거하거나 시드 기준으로 일반화한다(예: `keeping the reference subject's hair as in the seed`).
- 헤어 액세서리는 시드와 충돌하지 않으면 유지하고 충돌하면 제거 또는 정리한다. 모자나 후드처럼 머리를 가리는 의상 지시는 유지 가능하다.
- 수정한 내용은 `## 메모`에 "헤어스타일 지정 제거 / 시드 기준 일반화"를 한 줄 남긴다.

### 색과 빛 레퍼런스

자체 설계나 making-of 라운드에서 프롬프트를 새로 짤 때는 `gpt-image-gen` 「프롬프트에 색과 빛 지정」 순서대로 아래 카탈로그에서 팔레트, 조명, 공간 표기를 골라 적는다.

```link
pick: catalog
axis: [color.palette]
optional: true
note: 자체 설계나 making-of 라운드에서 프롬프트를 새로 짤 때만
```

```link
pick: catalog
axis: [light.setup]
optional: true
note: 자체 설계나 making-of 라운드에서 프롬프트를 새로 짤 때만
```

```link
pick: catalog
axis: [scene.depth, scene.atmosphere, scene.material, scene.layout]
optional: true
note: 자체 설계나 making-of 라운드에서 배경을 새로 묘사할 때만
```

- 인물 시드의 머리, 피부, 의상 색과 장소 시드의 건축, 재질은 시드를 우선하고 팔레트는 배경, 소품, 전체 색조에 적용한다.
- scrapped 모드에서는 원본의 색과 조명 지시를 바꾸지 않으며, 원본에 없어 보강한 항목만 `## 메모`에 적는다.
- making-of 라운드에서 고른 팔레트 번호와 조명 용어는 `## 메모`에 남겨 다음 라운드와 정식판에 이어 쓴다.

### 표정과 구도 레퍼런스

표정과 화면 구도는 `gpt-image-gen` 「인물의 표정과 구도 지정」 순서대로 아래 카탈로그의 FACS 표정과 샷 용어로 정한다(서소영 오버레이 시트는 `seosoyoung-canon`).

```link
pick: catalog
axis: [subject.expression, subject.head-angle]
optional: true
note: 인물의 표정과 고개 각도를 새로 정할 때만 (scrapped 모드는 원문 우선)
```

```link
pick: catalog
axis: [subject.gaze, subject.gesture]
optional: true
note: 인물의 시선 방향이나 손과 상체의 동작이 장면을 좌우할 때만 (scrapped 모드는 원문 우선)
```

```link
pick: catalog
axis: [subject.emotion]
optional: true
note: 감정을 감정어 대신 얼굴과 몸의 증거로 그려야 할 때만 (scrapped 모드는 원문 우선)
```

```link
pick: catalog
axis: [subject.hair-front]
optional: true
note: 새 인물을 디자인하거나 머리 모양을 바꾸라는 요청일 때만 (정본 인물은 정본의 머리를 따른다)
```

```link
pick: catalog
axis: [camera.shot-size, camera.angle, camera.lens]
optional: true
note: 구도를 새로 정할 때만 (scrapped 모드는 원문 우선)
```

- 표정은 AU 코드와 근육 동작으로 적고, 정밀 제어가 필요하면 같은 화풍의 `references/facs/`, `references/angles/`, `references/lighting/` 시트를 `--input-image`(절대경로)로 추가해 칸 캡션을 가리킨다.
- 구도는 샷 이름과 화면 가장자리 절단선으로 적고, 필요하면 선화를 마지막 `--input-image`로 넣어 구도만 참조한다.
- scrapped 모드에서는 원본의 표정과 구도 지시를 바꾸지 않는다. making-of 라운드의 AU 코드와 샷 번호는 `## 메모`에 남긴다.

## 시안 모드 (`--variants N`)

- 같은 prompt/input으로 N개 시안을 뽑아 R2 `gallery/{slug}/v1.png ... vN.png`에 올리며 Hugo 포스트(`.md`)는 작성하지 않는다.
- 시안 단계는 `--size 1024x1024 --quality low`로 가볍게 돌린다. 본 발행은 `--variants` 없이(또는 `--variants 1`) 다시 호출한다.
- 같은 prompt로 input만 바꿔 시안을 볼 때는 셸 루프로 input을 바꿔 호출한다.

```bash
python $AGENT_COMMON_FILES_DIR/skills/gallery-post/scripts/publish_card.py \
  --blog-root "$BLOG_WT" \
  --slug "header-diorama-test" \
  --prompt "Convert this into a miniature diorama style..." \
  --input-image "서소영.png" --input-image "Cloistermont.png" \
  --variants 3 --size 1024x1024 --quality low
```

```link
call: gallery-making-of
when: 시안 라운드를 여러 번 굴리거나 제작기로 발행할 때
```

## 실행 모드 (포그라운드 순차 실행)

이미지 생성 호출(`publish_card.py`, `gpt-image-gen/scripts/generate.py`)은 **항상 포그라운드(`run_in_background: false`)**로만 실행하고 `timeout`을 넉넉히(예: 540000ms) 잡는다. 시안 여러 장도 병렬로 돌리지 않고 한 장씩 순차 실행한다.

## 핵심 흐름과 스크립트

1. 프롬프트 또는 URL 수신 (필요 시 `web-fetch` 추출)
2. 영문 kebab-case `slug` 결정 (한글 slug 금지)
3. `publish_card.py` 호출 (`gpt-image-gen`의 `generate()`/`generate_edit()` 사용 -> R2 `gallery/{slug}/cover.png` 업로드 -> `content/gallery/{slug}.md` 작성)
4. 결과 URL과 이미지 보고 (제작기 요청 시 making-of로 본문 재구성, 시안 R2 객체 보존)
5. 사용자 확인 후 `$BLOG_WT` 커밋 및 푸시 (자동 커밋 금지. 단, 사용자가 "바로 푸시"나 "바로바로"로 답하면 즉시 진행)

```link
call: gallery-publish-card
when: publish_card.py를 부르기 전에
```

## 발행 모드와 본문 구조

| 모드 | 용도 | 본문 구조 | 시안 보존 |
|---|---|---|---|
| `cover-only` (기본) | cover 1장 발행 | `## 프롬프트` + (선택) `## 메모` | 없음 |
| `scrapped` | 외부 프롬프트를 우리 시드로 인스턴스화 (`--source` 필수, `--original-cover-url` 선택) | `## 오리지널`(선택) + `## 프롬프트` + `## 출처` + `## 메모` | 없음 또는 단일 라운드 |
| `making-of` | 다회차 시안 라운드 제작기 (`gallery-making-of` 정본) | `## 3줄 요약` + `## 의도와 시드` + `## N단계 ...` + `## 가장 흥미로운 지점` + `## 출처` + `## 메모` | 모든 라운드 시안 R2 보존, 본문 figure 그리드 노출 |

- `publish_card.py`에는 모드 옵션이 없다. `cover-only`/`scrapped`는 자동 생성 본문을 쓰고, `making-of`는 자동 생성 `## 프롬프트`를 제거한 뒤 라운드 흐름으로 재구성한다.
- `scrapped` 모드에서 `--original-cover-url`을 넘기면 재발행 시에도 `## 오리지널` 섹션이 유지된다.

## 운영 원칙

- **모델**: `gpt-image-gen` 기본값(`gpt-image-2.6-flare`) 사용. 정밀 편집은 `--model gpt-image-2.6-sunburst`, 시험 발행은 `--quality low`.
- **시드 정본**: `$AGENT_COMMON_FILES_DIR/skills/gallery-post/inputs/`에 두고 정본 시드(서소영, Cloistermont 등)는 git으로 추적한다.
- **썸네일 초점**: 얼굴이 나오는 cover는 `--cover-focus`(예: `"50% 18%"`)로 `cover.focus`(`object-position`)를 지정한다.
- **wireframe 변환 기본색**: 프롬프트에 색 지정이 없으면 흰 배경 + 어두운 선으로 아래 일본어 지침을 보강한다.
  ```text
  【色指定】
  - 背景は純白（pure white）
  - 線は濃いグレー〜黒（dark gray / black）
  - 単色の細い線のみ、塗りやシェーディングは一切なし
  - 紙に黒インクでデッサンしたような、清潔でミニマルな印象
  ```
- **사이즈 기준**: vertical 포스터 `1536x2304`(시험 `1024x1536`), 1:1 `2048x2048`, landscape `3072x2048` 또는 `1792x1024`.
- **메타데이터 필수**: 그림 벽에는 제목, 날짜, 태그를 숨기지만, 본 발행마다 `--title`과 `--alt`를 반드시 채운다. 출처가 있으면 `--source`에 기록한다.
- **프롬프트 전문 보존**: `cover-only`/`scrapped`는 실제 넘긴 인스턴스화 프롬프트 전문을 요약 없이 옮긴다(`making-of`는 라운드 본문에 핵심 축만 자연어로 녹임).
- **시안 R2 보존**: `making-of` 라운드 시안은 `{slug}-r2/v{1..3}.png`처럼 suffix slug로 분리해 본 cover와 충돌하지 않게 하고 삭제하지 않는다.

