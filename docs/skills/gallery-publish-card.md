---
title: gallery-publish-card
description: '서재 갤러리 카드 발행 스크립트 publish_card.py의 호출 예, 옵션, 산출물, 버킷 구분, frontmatter,
  공개와 비공개 분기, date 규칙을 정리한다. gallery-post가 카드를 발행할 때 스크립트를 부르기 전에 읽는다.

  '
tags:
- skill
- common-skill
- gallery-publish-card
- skill-body
source_path: skills/gallery-publish-card
id: pub_b876d02e4235
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:35.676Z'
---

# gallery-publish-card

`gallery-post`가 부르는 발행 스크립트 `publish_card.py` 사용법이다. `$BLOG_WT`는 `gallery-post` 「worktree 쓰기 계약」의 작업 워크트리다.

## 스크립트 사용법

```bash
# 모드 A: 생성 (text-to-image)
python $AGENT_COMMON_FILES_DIR/skills/gallery-post/scripts/publish_card.py \
  --blog-root "$BLOG_WT" \
  --slug "bergen-scandinavian-poster" \
  --title "베르겐 여행 포스터" \
  --alt "피오르와 항구 마을을 담은 스칸디나비아풍 여행 포스터." \
  --prompt "Create a premium editorial travel poster..." \
  --source "https://x.com/.../status/..." \
  --size 1536x2304

# 모드 B: 변환 (image-to-image)
python $AGENT_COMMON_FILES_DIR/skills/gallery-post/scripts/publish_card.py \
  --blog-root "$BLOG_WT" \
  --slug "library-wireframe" \
  --title "도서관의 선화" \
  --alt "책장 사이에 선 서소영을 흰 바탕에 검은 선으로 그린 그림." \
  --prompt "Convert this illustration into wireframe style..." \
  --input-image "서소영 (도서관).png" \
  --source "https://x.com/.../status/..." \
  --size 1024x1024
```

긴 프롬프트는 heredoc으로 변수에 담아 전달한다.

### 옵션

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `--slug` | URL slug (영문 kebab-case 강제) | (필수) |
| `--prompt` | 이미지 프롬프트 (영문 권장) | (필수) |
| `--title` | 짧은 한국어 제목(검색, 링크 이름, 상세 제목용; 그림 벽 미노출) | 본 발행 필수(비면 종료 코드 2) |
| `--alt` | 커버 묘사 대체 텍스트 1~2문장(`cover.alt`) | 본 발행 필수(비면 종료 코드 2) |
| `--source` | 출처 URL | 없음 |
| `--memo` | 짧은 메모(선택 사유 등) | 없음 |
| `--input-image` | 변환 모드 input 파일(절대경로 또는 짧은 이름, 다중 지정 가능) | 없음(생성 모드) |
| `--original-cover-url` | 원본 프롬프트 결과 이미지 R2 URL(`## 오리지널` 포함) | 없음 |
| `--original-cover-label` | `## 오리지널` 짧은 설명 라벨 | 없음 |
| `--cover-focus` | 썸네일 CSS `object-position`(예: `"50% 18%"`) | `center center` |
| `--size` | 가로x세로(1024 시리즈, `1536x2304`, `1792x1024`, `2048x2048`, `2048x3072` 등) | `1024x1024` |
| `--quality` | `low` / `medium` / `high` / `auto` | `high` |
| `--model` | OpenAI 모델 | `gpt-image-2` |
| `--dry-run` | 이미지 생성 및 업로드 생략(포스트만 작성) | `false` |
| `--variants` | 시안 N개 생성. N>1이면 preview 모드(`gallery/{slug}/v1.png ... vN.png` 업로드, `.md` 미작성) | `1` |
| `--draft` | `draft: true`로 발행(생성/업로드/파일 작성은 수행, Hugo 빌드 제외) | `false` |

## 산출물과 버킷 구분

- R2 객체: `gallery/{slug}/cover.png`
- 공개 URL: `https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/gallery/{slug}/cover.png`
- 블로그 포스트: `$BLOG_WT/content/gallery/{slug}.md`

갤러리 이미지는 위 기존 R2 버킷(`gallery/{slug}/`, `pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev`)을 쓴다. 서재 다이제스트 및 인사이트 아티클용 R2 버킷 `<media-bucket>`(`img.seosoyoung.eiaserinnys.me`, 키 `images/{slug}/`, 비밀 저장소, atom 카드)와 혼동하지 않는다.

## frontmatter

```yaml
---
title: "푸른 역의 저녁"
date: YYYY-MM-DDTHH:MM:SS+09:00
slug: "{slug}"
cover:
  image: "https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/gallery/{slug}/cover.png"
  alt: "푸른 저녁빛이 번진 작은 역과 벤치가 보인다."
  hiddenInList: false
source: "{원본 URL}"          # 있을 때만
model: "gpt-image-2"
draft: false                  # --draft 지정 시 true
---
```

## 공개와 비공개 (`--draft` 분기)

기본은 공개 발행(`draft: false`)이다. `--draft`를 주면 이미지 생성, R2 업로드, 파일 작성은 동일하게 수행하고 `draft: true`만 설정한다. 이후 공개 전환 시 이미지를 재생성하지 않고 `.md`의 `draft`만 `false`로 바꿔 커밋한다. (`--variants N>1` preview 모드는 `.md`를 쓰지 않으므로 무관)

아래 상황에서는 반드시 `--draft`로 시작하고 사용자 명시 승인 후 `false`로 전환한다.
- 단발 시안(`--variants 1`)의 톤이나 모더레이션 통과 여부가 불확실할 때
- 내부 검토용 시안 1장을 R2에 올려 둘 때
- `making-of` 도중 중간 채택 후보를 카드로 묶어 두되 아직 본 발행이 아닐 때

## frontmatter `date` 30분 마진

Hugo는 `buildFuture = false`가 기본이므로 `date`가 GitHub Actions 빌드 시각보다 늦으면 라이브 사이트에서 제외된다. `publish_card.py`는 KST 현재 시각에서 **30분 이전**으로 자동 설정하며, 이 마진을 임의로 줄이지 않는다. 빌드 후 라이브 URL이 404거나 그리드에 안 보이면 즉시 `date`를 더 이전으로 고쳐 재커밋, 재푸시한다(`blog-publish`와 동일 원칙).

