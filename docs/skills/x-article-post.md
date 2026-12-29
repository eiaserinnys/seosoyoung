---
title: x-article-post
description: '서재에 발행한 글 전문을 X Articles로 옮겨 @seosoyoung_ai에 게시한다. 마크다운 변환, 코드 이미지,
  3:1 헤더(원문 이미지가 있으면 잘라 쓰고 없으면 치비 서소영을 새로 그림), 이미지 수 상한, 초안과 발행 순서, 게시 확인을 다룬다. "이
  글 전문을 X에 올려줘", "아티클로 올려" 요청에 사용한다. 서재 다이제스트는 x-digest-post를 함께 쓴다.

  '
tags:
- skill
- common-skill
- x-article-post
- skill-body
source_path: skills/x-article-post
id: pub_65569bf2177f
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:53.332Z'
---

# x-article-post

서재에 발행한 Hugo 포스트를 X의 긴 글 형식(Articles)으로 게시한다. 스크립트는 `article.py`이며, 마크다운의 X `content_state` 변환은 `article_convert.py`, 코드 블록 PNG 렌더링은 `code_image.py`가 담당한다. 계정, 인증, 드라이런과 승인, 자수, 발행 이력, 스크립트 수정 절차는 `x-post`가 정본이다.

서재 다이제스트(`/digest/<slug>/`)를 X Articles로 올릴 때는 공용 스킬 `x-digest-post`를 함께 따른다.



## X용 원고 구성 규칙

- **일반 독자 눈높이의 한국어 후킹 제목**: 원문이 영어라도 X Articles 제목은 전문 용어를 배제하고 일반 독자가 바로 호기심을 느끼는 한국어 후킹 제목으로 바꾼다(예: 「페이블은 그림 속에 다른 에이전트가 해독할 수 있는 암호를 어떻게 숨겼을까?」). 서재 원문(`seosoyoung-blog`)의 영문 원제와 `## 3줄 요약`은 건드리지 않는다.
- **첫머리 대표 이미지와 캡션**: 서재 frontmatter의 `cover.image`는 X Articles 본문에 자동 포함되지 않는다. X용 마크다운 사본(`.local/x/<slug>.md`) 첫머리에 대표 이미지(`![alt](url)`)와 바로 아래 줄의 친근하고 캐주얼한 캡션(`*...*`)을 배치한다. 단, 아래 헤더 규칙대로 서재 커버를 잘라 X 표지로 썼다면 같은 그림을 첫머리에 넣지 않고 후킹 도입 문단으로 바로 시작한다.
- **3안 작성 후 별도 에이전트 선택**: X 타임라인 아티클 캡션(`article.preview_text`)은 첫 텍스트 블록의 앞 ~130자에서 자동 추출된다. `## 3줄 요약` 자리에 넣는 후킹 도입 문단, 첫 이미지 캡션, 한국어 후킹 제목은 서로 다른 각도의 후보 3안(A, B, C)을 먼저 작성한 뒤 별도 에이전트 세션(`seosoyoung-lite`)에 넘겨 가장 끌리는 1개 안을 고르게 한다.

## 실행 명령

```bash
A="$AGENT_COMMON_FILES_DIR/skills/x-post/scripts/article.py"

# 드라이런 (기본, 네트워크 없음). 요약과 content_state JSON을 $SCRATCH_WORKSPACE_DIR/.local/x/에 저장
python3 "$A" --markdown <포스트.md> --cover <X용 헤더 URL> --canonical-url https://seosoyoung.eiaserinnys.me/posts/<slug>/

# 게시
python3 "$A" --markdown <포스트.md> --cover <X용 헤더 URL> --canonical-url <서재 URL> --claim "글의 주장 한 줄" --execute
```

- 입력은 발행된 서재 글의 X용 변환 사본(`.local/x/<slug>.md`)이다. 제목은 frontmatter에서 읽으며 `--title`로 덮어쓸 수 있다.
- 커버는 서재 커버(3:2)를 그대로 쓰지 않고 3:1(1500x500) X용 헤더를 `--cover`로 넘긴다(`--no-cover`로 생략 가능).

## 헤더 이미지 규칙 (1500x500, 3:1)

원문 이미지가 있으면 잘라 쓰는 것을 우선하고, 없을 때만 치비 헤더를 생성한다.

1. **원문 이미지 기준**: 서재 글에 이미 실린 그림 중 원문 출처의 사진, 도판, 스크린샷, 또는 글이 다루는 실제 화면과 사진만 해당한다. 치비 삽화, 생성 그림, 코드 이미지, 인라인 SVG 캡처, 서재 글에 싣지 않은 그림은 제외한다.
2. **선정 순서**: 서재 커버(`cover.image`)가 원문 이미지면 먼저 검토한다. 3:1로 잘라 주제가 읽히지 않으면 본문의 다른 원문 이미지 중 얼굴, 장면, 핵심 물체가 가로로 놓인 것을 고른다. 글자 위주 캡처, 표, 세로로 긴 도표, 위아래가 모두 필요한 전신 사진, 자른 영역이 1000x333 미만(1.5배 초과 확대)인 그림은 제외한다.
3. **크롭 방법**: 원본은 `$SCRATCH_WORKSPACE_DIR/.local/blog-images/<slug>/`에서 가져오고 없으면 R2 공개 URL에서 내려받는다. 아래 스크립트를 `.local/tmp/x_header_crop.py`로 저장해 `python3 .local/tmp/x_header_crop.py <원본> "$SCRATCH_WORKSPACE_DIR/.local/blog-images/<slug>/x-header-1500x500.png" <세로 중심> [가로 중심]`으로 실행한다. 주 피사체가 세로 가운데 60% 안에 들고 위아래 가장자리에 얼굴이나 글자가 걸치지 않게 중심 값(0~1)을 정한다. 출력된 자른 영역이 1000x333 미만이면 다른 그림을 고른다.

```python
# x_header_crop.py <원본> <출력> <세로 중심 0~1> [가로 중심 0~1]
import sys
from PIL import Image
src, out, cy = sys.argv[1], sys.argv[2], float(sys.argv[3])
cx = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
im = Image.open(src).convert("RGB")
w, h = im.size
cw, ch = (h * 3, h) if w >= h * 3 else (w, w // 3)
left = min(max(round(w * cx - cw / 2), 0), w - cw)
top = min(max(round(h * cy - ch / 2), 0), h - ch)
im.crop((left, top, left + cw, top + ch)).resize((1500, 500), Image.LANCZOS).save(out)
print(f"원본 {w}x{h}, 자른 영역 {cw}x{ch} ({left},{top}), 1500x500으로 저장")
```

4. **검수 및 업로드**: 결과 이미지를 눈으로 확인한 뒤 `upload_blog_images.py`로 R2에 올려 공개 URL을 `--cover`로 넘긴다.
5. **치비 헤더 폴백**: 원문 이미지가 없거나 모두 제외되면 `generate-chibi-seosoyoung`의 `scripts/generate.py`에 `--scene "<가로 띠 구도 장면>" --output "$SCRATCH_WORKSPACE_DIR/.local/blog-images/<slug>/x-header-raw.png" --size 1536x512`를 넘겨 생성한다(인물과 소품을 가운데 가로 띠에 두고 위아래와 양 끝을 비움). 눈으로 확인한 뒤 Pillow `resize((1500, 500), Image.LANCZOS)`로 `x-header-1500x500.png`를 만들어 R2에 올린다.
6. **첫머리 중복 방지**: 서재 글 frontmatter 커버는 바꾸지 않는다. 표지로 잘라 쓴 그림은 X용 사본 첫머리에 다시 넣지 않는다. 서재 커버를 잘라 표지로 썼으면 본문의 다른 그림을 첫머리로 옮기지 않고 후킹 도입 문단으로 바로 시작하며, 본문 중간 그림은 원래 자리에 둔다. 본문의 다른 그림을 잘랐거나 치비 헤더를 썼으면 서재 커버를 첫머리 대표 이미지로 배치한다.

## 마크다운 변환과 제약

- **기본 구문**: `##`는 큰 제목, `###`는 작은 제목으로 변환된다. 굵기, 이탤릭, 취소선, 링크는 유지된다. 한 줄 `![alt](url)` 바로 아래 줄(빈 줄 없음)의 `*...*`는 이미지 캡션이 된다(빈 줄이 있으면 alt가 들어가므로 X용 사본에서 빈 줄 제거). 사이드 노트는 `[1]`, `[2]` 번호로 바뀌고 글 끝 「주석」 절에 모인다. `--canonical-url` 지정 시 주석 앞에 `서소영의 서재 원문: URL`이 붙고, 서재 내부 상대 링크(`](/posts/...)`)도 절대 URL로 변환된다. `\~`는 `~`로 풀린다.
- **코드 블록**: `code_image.py`가 블록마다 PNG를 렌더링해 이미지 블록으로 삽입한다(Pillow 및 `skills/x-post/assets/fonts/` D2Coding 글꼴 사용). 첫 줄이 `//`나 `#` 주석이면 그 텍스트가 캡션이 된다. `$SCRATCH_WORKSPACE_DIR/.local/x/code-images/<파일명>/code-N.png`에 드라이런에서도 저장되므로 게시 전 한두 장을 눈으로 확인한다. 코드 이미지도 본문 이미지 상한에 포함된다.
- **트윗 임베드**: 한 줄 전체가 `https://x.com/<handle>/status/<id>`이면 `post` 엔티티로 임베드된다. Articles는 동영상과 GIF를 지원하지 않으므로 서재 글의 `<video>` 태그는 원작자 트윗 URL 한 줄로 바꾼다.
- **표**: 헤더 줄, 구분 줄, 본문 줄로 된 파이프 표는 `code` 엔티티(고정폭)로 들어간다. 구분 줄이 없으면 거절되며, 정렬 표기(`:---`, `---:`)는 `---`로 정규화된다. 표 칸 안의 각주 `[^n]`은 변환기가 치환하지 않으므로, 본문 각주 등장 순서 번호(`[7]` 등)로 X용 사본에서 직접 바꾼다.
- **미지원 구문 차단**: Hugo 숏코드, `<strong>`/`<em>` 밖의 HTML(`<video>`, `<https://...>` 자동 링크 포함)이 있으면 줄 번호를 출력하고 멈춘다. X용 사본에서 수정한다(`<https://...>`는 `[텍스트](URL)`로 변경).

## `@` 멘션 규칙

X는 블록 텍스트에서 `@`나 전각 `＠` 바로 뒤의 영문, 숫자, 밑줄을 백틱(`` `@handle` ``), 굵기, 링크 글자, 각주, 출처 안에서도 모두 X 계정 멘션(`x.com/<핸들>`)으로 연결한다. 인용한 사람의 실제 X 계정일 때만 `@`를 붙인다.

- X 계정은 원작자, 공식 발표자, 요약 계정, 논평자 모두 백틱 없이 `Ryan(@wheresryan22)`처럼 적는다.
- `@`를 붙이기 전 인용한 X 포스트 URL(`x.com/<핸들>/status/...`)이나 계정 프로필로 실제 계정인지 확인한다. 확인하지 못한 핸들은 `@` 없이 이름만 적는다.
- 유튜브, 빌리빌리, 인스타그램, 틱톡 등 타 서비스 핸들에는 `@`를 붙이지 않는다. `[유튜브 채널 fo_yege1664](https://www.youtube.com/@fo_yege1664)`처럼 서비스 이름과 링크로 적는다(링크 URL은 멘션이 되지 않음).
- 프롬프트 인용의 `@Image1` 같은 표기도 멘션으로 연결되므로, 원문 유지가 필요하면 펜스 코드 블록(코드 이미지)에 넣고 문장 속에서는 `@`를 빼고 `Image1`로 쓴다.
- 드라이런의 「멘션(X 계정으로 연결)」 줄을 게시 전에 전수 확인해 타 서비스 핸들이나 미확인 계정이 섞이지 않았는지 점검한다.

## 업로드, 상한, 게시 및 확인

- **이미지 업로드**: R2 공개 URL에서 자체 User-Agent로 내려받아 OAuth 1.0a로 X에 업로드한다(로컬 파일과 코드 이미지는 직접 업로드). v2 `/2/media/upload` 실패 시 v1.1로 폴백한다.
- **본문 이미지 수 상한**: 23장과 커버는 통과하고 28장과 커버는 400(`The specified article could not be found or is not owned by the authenticated user.`)으로 거절된다(상한 24~28장 구간). 해당 400 오류가 나오면 영상 포스터 등 서재 원문으로 대체 가능한 이미지부터 줄인다. 초안 생성 실패 시 X에 잔여물은 남지 않는다.
- **게시 순서**: 초안 생성(`POST /2/articles/draft`) 후 발행(`POST /2/articles/{id}/publish`) 순으로 진행한다. 발행 실패 시 초안 ID를 출력하고 멈춘다(`--draft-only`는 초안만 생성). 초안만 만든 뒤 발행할 때는 `POST /2/articles/{id}/publish` 호출 후 `history.record`로 이력을 남긴다. 초안 수정, 예약, 삭제 API는 없으며 수정은 X 웹 Articles 편집기에서 발행을 내린 뒤 한다.
- **승인**: 이미 서재에 발행된 글을 옮기는 경우 문안 확인을 생략하고, 사용자 요청 시 드라이런으로 이미지 수와 주석 수를 확인한 뒤 바로 게시한다. 서재에 없는 새 글은 드라이런 요약을 먼저 제시한다.
- **비용**: Articles 단가는 미확인 상태다.
- **게시 후 확인**: `GET /2/tweets/{post_id}?tweet.fields=article`로 `article.title`, `article.preview_text`, `article.plain_text`, `media_entities` 개수, `article.entities`의 `tweets`/`code` 개수, `article.cover_media` 존재 여부, `article.entities.mentions`의 `username`이 드라이런 멘션 목록과 일치하는지 대조한다.

## 실패 처리

| 증상 | 원인과 조치 |
|---|---|
| Article 변환 실패(미지원 구문) | 출력된 줄 번호의 숏코드나 HTML을 X용 사본에서 수정한 뒤 재실행한다 |
| 게시 실패 후 초안 ID만 출력 | 초안이 X에 남아 있으므로 같은 명령을 바로 재실행하지 말고 원인 해결 후 X 웹에서 남은 초안을 삭제한다 |
| `article.py`나 `code_image.py` 없음 | 해당 노드 배포 체크아웃이 구버전이다. `x-post` 「스크립트를 고칠 때」의 `git pull --ff-only`로 최신화한다 |
| `ModuleNotFoundError: PIL` | 해당 노드 파이썬에 Pillow를 설치한다 |

