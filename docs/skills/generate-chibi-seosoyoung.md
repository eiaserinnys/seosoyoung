---
title: generate-chibi-seosoyoung
description: '정본 치비 서소영 라인아트(흑백 펜선, 순백 배경, 하늘색 포인트) 삽화를 한 장 또는 시리즈로 생성한다. "치비 서소영",
  "블로그 치비 삽화" 요청 시 사용. 풀컬러, 일반 초상화에는 쓰지 않는다.

  '
tags:
- skill
- common-skill
- generate-chibi-seosoyoung
- image-generation
- editorial-illustration
- skill-body
source_path: skills/generate-chibi-seosoyoung
id: pub_29442b0ca47b
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:13.207Z'
---

# 치비 서소영 일러스트 생성

블로그, 다이제스트, 인사이트 글에 쓰는 정본 치비 서소영 라인아트 삽화를 생성한다.

## 지원 자산

경로: `$AGENT_COMMON_FILES_DIR/skills/generate-chibi-seosoyoung/`
- 실행기: `scripts/generate.py`
- 화풍/정체성 정본: `data/style.json`
- 화풍 참조 이미지: `assets/style-reference.png`

스킬 본문 정본은 atom이며 공통 저장소에 `SKILL.md` 사본을 만들지 않는다.

## 정본 화풍

- 가는 검은 펜선의 귀여운 치비 라인아트, 순백 배경과 넉넉한 여백
- 흰 한복 + 하늘색 깃/허리끈/작은 장식, 긴 검은 머리의 낮은 양갈래 + 작은 비즈 장식
- 최소 명암과 하늘색 단일 포인트, 글 논점을 드러내는 상징적 행동과 소품
- `style-reference.png`와 `style.json`을 함께 써야 화풍과 정체성이 고정된다. 3D 클레이, 검정/보라 초상화, 포토리얼, 풀컬러 애니를 대체 참조로 쓰지 않으며, `color-palette`나 `lighting-setup`을 덧붙이지 않는다.

## 장면 계획

- 블로그 기본 밀도: 커버 1장 + 주요 H2당 1장(시각 논점이 같은 인접 섹션은 최대 2개 통합 가능, 삽화 없는 구간이 2개 섹션을 넘지 않게 배치).
- 감정문 대신 그릴 수 있는 행동, 소품, 공간 관계로 서술하고 장면마다 서로 다른 행동(질문, 비교, 수렴, 충돌, 발견)을 배정한다.
- 샷 크기/앵글은 영어 표기로 지정하고(예: `Medium shot, high angle`), 표정은 FACS AU 코드와 근육 동작으로 적는다. 아래 카탈로그의 이미지는 화풍이 섞이므로 입력 이미지로 넣지 않는다.

```link
pick: catalog
axis: [camera.shot-size, camera.angle]
```

```link
pick: catalog
axis: [subject.expression]
```

행동과 감정이 논점이면 감정문 대신 아래 카탈로그에서 그릴 수 있는 시선, 몸짓, 감정의 증거를 고른다.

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

## 드라이런 검증과 생성

실제 API 호출 전 모든 장면을 `--dry-run`으로 확인한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/generate-chibi-seosoyoung/scripts/generate.py" \
  --scene "<구체적인 상징 장면>" \
  --output <결과 PNG 경로> \
  --dry-run
```

드라이런 확인 항목:
- `mode`: `image-to-image`, `reference`: 공통 `style-reference.png`, `model`: `gpt-image-2.6-flare`, 기본 크기 `1536x1024`
- 순백 배경, 하늘색 단일 포인트, 흰 한복, 텍스트/3D 클레이 금지 포함
- 장면 설명이 정본 화풍 설명을 중복하지 않고 글의 구체적 논점만 담음

확인 후 `--dry-run`을 빼고 실행한다. 기존 결과 교체 시에만 `--force`를 주고, 별도 화풍 변경 요청이 아니면 `--reference`를 쓰지 않는다.

- **움직이는 GIF**: 이 실행기 대신 `gpt-image-gen`에 `--input-image assets/style-reference.png --output-format gif --background opaque`를 준다. 프롬프트 첫 단락에 `style_prompt`와 같은 정본 화풍/외형을 적고 참조 이미지의 소품과 포즈는 따르지 않도록 명시한다.
- **자원 제한**: `hub-node`에서는 공통 heavy-work 락 규칙을 따르고, 다른 노드에서도 최대 2장씩 생성/검증한다.

## 시각 검증

모든 생성 이미지를 `view_image`로 직접 확인한다:
- 가는 검은 라인아트, 순백 배경, 하늘색 단일 포인트, 흰 한복/하늘색 띠, 검은 양갈래/비즈 장식
- 작은 화면에서도 읽히는 장면 관계, 인물 복제/손/얼굴 붕괴/소품 잘림 없음
- 글자, 로고, 워터마크, 컬러 배경 없음, 세트 내 얼굴/머리/옷/선 굵기 일관성

실패 장면만 같은 시드로 재생성하며, 스타일 이탈 시 깨진 금지 조건을 한 줄 추가 명시한다.

## 블로그 배치

- 파일명: `01-cover.png`, `02-<section-slug>.png`, `03-<section-slug>.png` ...
- 스테이징: `$SCRATCH_WORKSPACE_DIR/.local/blog-images/<post-slug>/` -> `upload_blog_images.py`로 R2 버킷 `<media-bucket>`의 `images/<post-slug>/`에 업로드(이미지는 git에 넣지 않음).
- **커버(`01-cover.png`)는 frontmatter에만 등록하고 본문에 중복 삽입하지 않는다** (PaperMod가 상단에 자동 렌더링):

```yaml
cover:
  image: "https://img.seosoyoung.eiaserinnys.me/images/<post-slug>/01-cover.png"
  alt: "<커버 장면을 구체적으로 설명하는 한국어 대체 텍스트>"
images:
  - "https://img.seosoyoung.eiaserinnys.me/images/<post-slug>/01-cover.png"
```

- 본문 삽화(`02-` 이후)는 `https://img.seosoyoung.eiaserinnys.me/images/<post-slug>/<파일명>` 전체 URL과 구체적 한국어 대체 텍스트로 대응 H2 논점 직후에 배치한다.
- 스타일 출처 각주: 「느낌적인 느낌을 숫자로 옮기는 일」의 치비 서소영 라인아트를 참조하여 `gpt-image-2.6-flare` image-to-image로 생성했음을 표기한다.
- 이미지 생성 요청은 커밋/푸시/발행/배포 권한을 뜻하지 않으므로 명시 요청 시에만 이어간다.

## 완료 보고

생성/채택 수, 저장 위치, 시각 검증 결과, 커버/섹션 매핑(배치 시), 재생성 및 잔여 예외만 간결하게 보고한다.
