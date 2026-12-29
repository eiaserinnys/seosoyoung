---
title: digest-post
description: '외부 자료를 사실 위주로 요약해 블로그 /digest/에 빠르게 발행한다(피어 리뷰 게이트 없음). "다이제스트로 정리해줘"
  요청 시 사용. 인사이트 아티클은 insight-article.

  '
tags:
- skill
- common-skill
- digest-post
- skill-body
- SKILL.md
source_path: skills/digest-post
id: pub_7846531520b5
category: skill
subcategory: common
updated_at: '2026-12-28T08:25:57.340Z'
---

# digest-post

외부 자료의 핵심을 사실 위주 정리체로 충실히 요약해 Hugo 블로그(서소영의 서재) `/digest/` 섹션에 게시하는 스킬이다. 인사이트 아티클(`/posts/`)의 피어 리뷰 게이트 없이 빠르게 발행한다.

## 적용 범위와 호출 경로

사용하는 경우:
- 사용자 직접 요청: "다이제스트로 정리해줘", "다이제스트 포스팅해줘", "다이제스트를 남겨줘", "요약 정리만 올려줘", "보고만 남겨줘", "digest로 올려줘"
- 다른 스킬 자동 호출: `atom-reference-digest` 5A 단계

다른 스킬을 쓰는 경우:
- 자기 논점이 있는 인사이트 아티클(`/posts/`): `insight-article`
- 자료 소화(atom 카드 생성) 자체: `atom-reference-digest`

## 독자 이해 기준 적용

서재 글쓰기 원칙 > 「에디토리얼 9원칙」의 「독자 이해 원칙」이 정본이다. 초안 작성 전에 반드시 `compile_subtree(node_id="<PRIVATE_NODE_ID>", depth=0)`로 본문을 읽고 적용한다.

## 공용 절차: `blog-publish`와 `blog-images`

쓰기, 워크트리 `$BLOG_WT`, frontmatter 기술 규칙(`date` 30분 마진, `math: true`, `sidenotes: true`, 커버와 OG 두 키, 마크다운 렌더링 함정), 발행 스크립트와 라이브 검증, 세라피엘 화면 검수 위임문, 무거운 검증은 `blog-publish`를 따른다(`section=digest`).



이미지 수집, 스테이징, R2 업로드, 커버 선정과 본문 중복 금지, 치비 삽화는 `blog-images`를 따른다. 다이제스트는 원문 이미지 인용과 원문 이미지 커버를 우선하며 「글이 많은 구간의 치비 삽화」를 적용한다.

```link
call: blog-images
when: 원문 이미지 인용, 커버와 OG 이미지, 치비 삽화를 다룰 때
```

## 발행 병합 정책

다이제스트(`/digest/`)는 내용 충실도 확인, 문장 게이트, 화면 검수, 검증 10종을 통과하면 작성자가 직접 `main`에 머지(또는 push)해 배포와 라이브 검증까지 마친다. self-merge 금지는 피어 리뷰가 필요한 인사이트 아티클(`/posts/`)에만 적용한다.

## 파일 경로와 frontmatter 표준

파일 경로: `$BLOG_WT/content/digest/{slug}.md`

- **slug**: 영문 소문자와 하이픈(예: `meti-music-industry-2024`). 같은 자료로 인사이트 아티클(`/posts/`)을 후속 발행할 때는 URL 충돌 방지를 위해 다른 slug를 쓴다.
- **series 금지**: 다이제스트 frontmatter에는 `series`를 넣지 않는다.
- **커버 포맷**: 커버 이미지는 PNG나 JPG로 둔다(WebP는 X 링크 카드가 표시되지 않음).

YAML frontmatter 키 표준(실제 파일에서는 YAML 구분자로 감싼다):

```yaml
title: "{소스명}" # 원문 제목 그대로. '다이제스트' 접미사 금지
date: YYYY-MM-DDTHH:MM:SS+09:00 # 현재 시각보다 최소 30분 이전
tags: ["세부 키워드 2~5개"] # blog-taxonomy 정본. `AI` 태그 신규 부여 금지
categories: ["{주제 6종 중 1개}"] # blog-taxonomy 주제 6종 중 경계 판정 규칙으로 1개
subjects: ["{해당 대분류의 세부 주제 1개}"] # blog-taxonomy subjects 표에서 1개 (검증 8)
summary: "1~2문장 핵심 메시지. 자료가 무엇을 다루고 어떤 결론에 닿는지."
math: true # 본문에 수식이 있을 때만 추가
sidenotes: true # 항상 포함
ShowToc: true
TocOpen: false
cover:
  image: "https://img.seosoyoung.eiaserinnys.me/images/{slug}/{대표-이미지}" # 이미지가 있을 때 필수
  alt: "{대표 이미지 장면 설명}"
images:
  - "https://img.seosoyoung.eiaserinnys.me/images/{slug}/{대표-이미지}"
```

### 태그, 카테고리, 세부 주제 정본

```link
include: blog-taxonomy
```

1. **카테고리 1개**: 주제 6종(`에이전트와 코딩`, `모델과 연구`, `AI 산업`, `경제와 사회`, `게임`, `창작과 문화`) 중 1개를 선택한다. `"다이제스트"` 고정 카테고리는 사용하지 않는다.
2. **세부 주제 1개**: `blog-taxonomy` 「subjects」 표에서 선택한 대분류 소속 세부 주제 1개를 `subjects: ["..."]`로 적는다. 세부 주제가 다른 대분류에 속하면 `categories`도 그 상위 대분류로 맞춘다(검증 8 강제).
3. **태그 2~5개**: 기존 태그 재사용을 우선하며 `AI` 태그와 카테고리와 겹치는 광의 태그는 신규 부여하지 않는다.

기존 태그와 분류 빈도 조회:

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/list_existing_tags.py" --top 50
# 옵션: --section digest, --root <경로>
```

## 본문 구조 템플릿

3줄 요약 뒤 본문은 원문 핵심을 이해하는 데 필요한 사례, 설명, 이유를 제공한다. 요약의 권고 목록만 본문으로 반복하지 않는다.

```markdown
## 3줄 요약

1. 자료의 정체, 발신자, 시점, 목적.
2. 핵심 진단 또는 주요 발견.
3. 정책 제언, 결론, 행동 함의.

## {첫 섹션 제목: 자료의 본 구조를 따른다}

{사실 위주 정리. 추론과 논평은 자제. 표와 목록을 적극 활용.}

## 가장 흥미로운 지점

{자료를 읽고 가장 인상 깊었던 1~2문단. 자기 견해는 가볍게만.}

## 출처

{발행 기관, 저자, 발표일}

- 원문: <{원본 URL}>
```

## X 타임라인을 못 읽을 때의 대체 자료

X 계정 타임라인 조회가 막힌 환경에서 개발 기록과 날짜를 수집할 때는 아래 공개 경로를 사용한다.

- **Bluesky 공개 API**: `https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor={handle}&limit=100&filter=posts_no_replies` (인증 없이 게시 시각, 좋아요 수, `embed.thumbnail`, `embed.images[].fullsize` 조회)
- **Reddit (arctic-shift)**: `https://arctic-shift.photon-reddit.com/api/posts/search?author=...&limit=100`, `/api/comments/tree?link_id=...`. 영상은 `https://v.redd.it/{id}/DASH_1080.mp4`(없으면 `CMAF_1080.mp4`)를 User-Agent만 붙여 내려받는다.
- **Steam 공지**: `https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=...&count=100&maxlength=4000&format=json`. 출시 여부는 appdetails의 `release_date.coming_soon`으로 확인한다.

## 원문 이미지 인용과 치비 삽화

- 원문 이미지 인용을 기본값으로 한다.
- 원문에 인용할 이미지가 없으면 `blog-images` 「치비 서소영 삽화」로 커버와 본문 그림을 채우고, 원문 이미지가 있어도 글이 길게 이어지는 구간에는 「글이 많은 구간의 치비 삽화」를 적용한다.
- 사용자가 이미지 생성 금지나 원문 이미지만 사용을 명시한 경우에만 생성하지 않고, 그 사실을 맺음말이나 「출처」에 짧게 밝힌다.
- **이미지와 캡션은 붙여 쓴다**: 블로그 본문에 이미지와 캡션을 넣을 때는 이미지 마크다운(`![대체 텍스트](이미지 URL)`) 바로 다음 줄에 빈 줄 없이 기울임 캡션(`*캡션*`)을 붙여 쓴다. 각주가 붙는 캡션은 `*캡션*[^1]`처럼 별표 밖에 두면 `display: block`인 `<em>` 아래 새 줄 왼쪽 끝에 각주 번호만 떨어지므로, `*캡션[^1]*`처럼 각주를 별표 안쪽에 넣어 붙여 쓴다. `seosoyoung-blog`의 `assets/css/30-post.css`가 `.post-content p > img + em` 선택자(13px 보조 색, 가운데 정렬, 일반체, 8px 간격)로 캡션을 꾸미기 때문이다. 이미지와 캡션 사이에 빈 줄이 들어가면 `<p>`가 분리되어 캡션 스타일이 적용되지 않고 18px 본문 기울임으로 렌더링된다.

올바른 예:

```markdown
![대체 텍스트](이미지 URL)
*캡션*
```

잘못된 예(빈 줄 때문에 `<p>`가 분리된다):

```markdown
![대체 텍스트](이미지 URL)

*캡션*
```

## 작성 규칙

- **독자 이해 원칙**: 대상 독자와 아는 용어를 작업 메모에 정하고, 원문을 읽지 않았다고 가정해 핵심 주장마다 필요한 사례와 이유를 대조해 충실히 정리한다(모든 사례를 옮기거나 자기 논점을 추가하지 않음).
- **문체**: 사실 위주 정리체 + 해라체. 1인칭은 `나는`/`내가`를 쓰며 존댓말(`저는`/`제가`)과 혼용하지 않는다.
- **금지 어휘와 문장 지문**: 문장 게이트 1패스의 두 정본(금지 표현 정본, 압축과 팽창 지문 사전)을 따른다. 요약 시 동작을 명사형으로 굳히거나 주어와 접속사를 생략하는 압축 지문을 피하고 풀어 쓴다.
- **「가장 흥미로운 지점」 도입**: 매번 다르게 연다(금지 표현 정본 §10 상투 도입 금지).
- **수치와 인용**: 자료에 없는 수치를 추정하지 않는다. 인용은 `>` blockquote, 표는 마크다운 표로 작성한다.
- **마크다운 렌더링 함정**: `blog-publish` 「마크다운 렌더링 함정」 준수.
- **추적성**: atom 소스 카드의 `source_ref`와 frontmatter URL을 일치시킨다.

## 발행 전 문장 게이트와 화면 검수

초안 작성 완료 후 발행 스크립트 호출 전에 `sentence-gate`를 Pass 0부터 Pass 3까지 수행한다. 「갈래별 매개변수」 표의 다이제스트 열을 따르며, 3패스 `--draft`는 `$BLOG_WT/content/digest/{slug}.md`다.

```link
call: sentence-gate
when: 초안 작성이 끝나면 (발행 스크립트 전)
```

- 문장 게이트의 「통과 후」(내용 충실도 재확인)와 「기록」까지 마친 원고만 다음 단계로 넘긴다.
- 발행 병합 전 세라피엘 화면 검수에는 독자 이해 원칙의 모바일 가독성 항목을 포함하고, 위임문은 `blog-publish` 「세라피엘 화면 검수 위임문」 틀로 작성한다(`section=digest`).

## 발행과 이력 기록

통과한 원고는 `blog-publish` 「발행 스크립트」로 발행한다(`--section digest`, 커밋 메시지 `digest: {요약}`). 스크립트가 마지막 줄에 출력한 라이브 URL을 완료 보고에 포함한다. 같은 세션에서 인사이트 아티클까지 이어가면 `blog-publish` 「다이제스트와 인사이트 아티클 묶어 발행」을 따른다.

```link
call: insight-article
when: 같은 세션에서 같은 자료로 인사이트 아티클까지 이어갈 때
```

라이브 URL과 배포 확인이 끝나면 `update_clip_result`와 완료 보고 전에 반드시 `blog-history-record`를 발동해 `서소영의 서재 > 발행 이력`에 카드 1장을 남긴다(글 1편 = 카드 1장). 카드를 만들지 못했으면 발행을 완료로 보고하지 않고 "발행 이력 카드 미생성"을 보고에 적는다.

```link
call: blog-history-record
when: 발행 스크립트의 라이브 URL 확인 직후, 결과 회수와 완료 보고 전
```

## 클리핑 요청 결과 회수 (클리퍼 MCP)

요청에 `clip_id` UUID가 포함된 클리퍼 디스패치일 때만 수행한다(`atom-reference-digest` 5A 단계 위임 호출 시에는 상위 스킬이 수행하므로 중복 호출 금지).

- `update_clip_result` 인자:
  - `clip_id`: 전달받은 UUID 그대로
  - `summary`: 다룬 자료와 핵심 결론 1~3문장
  - `result_url`: 배포와 라이브 검증(200)을 통과한 공개 URL(`https://seosoyoung.eiaserinnys.me/digest/{slug}/`, 자격증명 제외)
  - `summary_session_id`: 현재 `<soulstream_session>.agent_session_id` UUID
- 라이브 URL 미확정(404/미배포), 클리퍼 MCP 미연결, 호출 실패 시 성공으로 보고하지 않고 클립 ID와 실패 사유를 그대로 보고한다.
- 클립 디스패치 카드는 결과 회수 완료 후 검수 대기에 두지 않고 스스로 완료한다.

```link
call: card-work
when: 클립 디스패치 카드를 결과 회수까지 마치고 스스로 완료할 때
note: 「정기 작업 카드는 담당이 완료한다」
```

