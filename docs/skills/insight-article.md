---
title: insight-article
description: '기술 인사이트를 블로그 /posts/에 작성, 검증, 퍼블리싱하는 엔드투엔드 스킬(내용, 에디토리얼 이중 검증). "인사이트
  아티클", "블로그 포스팅해줘" 요청과 content/posts/ 파일 생성, 수정 시 사용. 다이제스트는 digest-post.

  '
tags:
- skill
- common-skill
- insight-article
- skill-body
source_path: skills/insight-article
id: pub_cf2577c7c09a
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:35.092Z'
---

# insight-article

기술 인사이트를 Hugo 블로그(서소영의 서재) 마크다운 포스트(`/posts/`)로 작성하고 검증, 발행하는 절차다.

## 독자 이해 기준 적용

서재 글쓰기 원칙 > 「에디토리얼 9원칙」의 「독자 이해 원칙」이 정본이다. 초안 작성 전에 atom `compile_subtree(node_id="<PRIVATE_NODE_ID>", depth=0)`로 해당 본문을 반드시 읽는다.

## 공용 절차: `blog-publish`와 `blog-images`

서재 쓰기와 발행은 `blog-publish`를 따른다(`section=posts`). 워크트리 `$BLOG_WT`를 만들고 그 안에서만 쓴다. 커밋과 푸시는 작업 브랜치와 PR까지만 수행하며 `main` 직접 푸시와 self-merge는 하지 않는다. 작업 브랜치 라이브 검증은 PR 머지와 배포 뒤로 유예한다.



이미지는 `blog-images`를 따른다. 인사이트 아티클의 기본값은 치비 서소영 커버, 본문 원자료 이미지 우선, 주요 H2 기준 삽화 배치다. 다이제스트용 「글이 많은 구간의 치비 삽화」 규칙은 적용하지 않는다.

```link
call: blog-images
when: 커버와 본문 이미지를 수집, 생성, 업로드할 때
```

전용 에이전트와 스크립트 역할 분담:
- **Phase 2 내용 검증**: `content-validator`
- **Phase 3 에디토리얼 검증**: `editorial-validator`
- **Phase 3.5 외부 피어 리뷰**: `writer-seosoyoung` (`insight-peer-review`)
- **Phase 3.7 문장 게이트**: `sentence-gate`
- **Phase 4.5 커버와 본문 이미지**: `blog-images`, `generate-chibi-seosoyoung`
- **Phase 5 발행**: `blog-publish` 발행 스크립트(`--section posts --blog-root "$BLOG_WT"`)

## 호출 경로

1. **사용자 직접 요청**("이 내용 블로그에 올려줘", "인사이트 아티클 만들어" 등): 판정 게이트를 건너뛰고 즉시 Phase 0부터 시작한다.
2. **다른 스킬에서 자동 호출**(`atom-reference-digest` 등): 아래 판정 게이트를 통과해야 진행한다.

### 자동 호출 시 판정 게이트

호출 스킬에서 소스 원문, 핵심 지식 카드 목록, 기존 지식 연결점, 도출된 인사이트, (교차 가치 시) 묶을 레퍼런스 목록과 통일 시각을 받는다.

- **자동 트리거 기준**: (1) 단독 가치(새 프레임워크나 사고 모델, 데이터 기반 업계 구조 변화 분석, 반직관적이고 설득력 있는 주장), (2) 교차 가치(지식 트리의 다른 레퍼런스 2~3종을 통일된 시각으로 묶음).
- **기각 기준**: 단순 팩트 보도, 제품 출시나 수치 업데이트, 깊은 인사이트 없는 현황 정리, 새 관점 없는 기존 유사 주제 반복.
- **호출 직후 적대적 자가 심사**: (1) 단순 요약이라면 atom 카드로 충분하지 않은가, (2) 목록이 아닌 하나의 관점이 관통하는가, (3) 교차 묶음이 자연스러운가. 기각 시 포스팅하지 않고 기각 사유를 반환한다.

## 파이프라인 개요

```text
소스 입력 -> Phase 0 레퍼런스 수집 -> Phase 1 초안 작성 (두괄식)
  -> Phase 2 내용 검증(content-validator) -> Phase 3 에디토리얼 검증(editorial-validator)
  -> Phase 3.5 외부 피어 리뷰(insight-peer-review) -> Phase 3.7 문장 게이트(sentence-gate)
  -> Phase 4 사용자 퇴고 -> Phase 4.5 커버와 본문 시각 자료
  -> Phase 5 발행(publish_blog_post.sh + blog-history-record) -> Phase 6 트위터 소개문
```

## Phase 0: 레퍼런스 수집

초안 작성 전에 인용할 레퍼런스를 먼저 정리한다. 레퍼런스 없는 인사이트 아티클은 쓰지 않는다.

1. 근거 자료 목록화(논문, 블로그, 발표 영상, 트윗, GitHub 리포, 책, 대화).
2. 각 소스에서 인용할 핵심 사실, 수치, 주장 추출.
3. 각주 `[^N]`으로 정리하고 frontmatter에 `sidenotes: true`를 **항상** 넣어 데스크톱(1200px 이상)에서 사이드 노트로 표시되게 한다.
   ```markdown
   [^1]: 저자명, "제목", 출처, 연도 (URL)
   ```

규칙:
- 모든 사실적 주장에 출처를 단다(주관적 해석과 논리 추론 제외). 원본 URL이 있으면 포함한다.
- atom 지식 트리에서 꺼냈더라도 atom 노드가 아닌 **원본 출처**를 적는다.
- 각주 정의(`[^N]: ...`)는 파일 말미에 모으고 본문에는 `[^N]` 마커만 둔다. 옛 `{{< sn >}}` 숏코드는 쓰지 않는다.
- 수집은 넓게, 본문은 좁게 한다. 논증에 실제 쓰이는 근거만 본문에 두고 나머지는 각주로 내리거나 뺀다(원칙 10).
- 단일 대화나 개인 경험이 소스여도 근거 맥락을 반드시 밝힌다.

## Phase 1: 소스에서 초안 작성

공통 정본의 독자 이해 원칙을 적용한다. 대상 독자와 배경지식을 작업 메모에 간단히 정한다. 도입은 핵심 주장과 독자 효용을 제시하고, 본문은 근거와 해석 사이의 추론을 설명하며, 원문이나 전편을 안 읽은 독자도 이해할 배경과 용어를 제공한다.

### 소스 유형별 처리

| 소스 | 처리 방법 |
|---|---|
| URL (아티클) | `web-fetch` (`main.py`)로 본문 추출 |
| URL (GitHub) | `atom-reference-digest`로 분석 |
| 트윗/X 스레드 | `web-fetch` (`fetch_thread.py`) |
| 영상 URL | 트랜스크립트 추출, 없으면 사용자 요청 |
| 대화 내용 | 현재 세션 대화에서 핵심 통찰 정리 |
| 기존 HTML 아티클 | `web-fetch` 또는 `curl`로 추출 후 마크다운 변환 |

### 마크다운 포스트 구조 (두괄식)

```markdown
---
title: "제목"
date: YYYY-MM-DDT00:00:00+09:00  # 현재 시각보다 최소 30분 이전 (blog-publish 「date」)
tags: ["태그1", "태그2"]
categories: ["카테고리"]
subjects: ["세부 주제"]  # blog-taxonomy 「subjects」 표에서 하나. categories는 그 상위 대분류
series: ["시리즈명"]  # 관련 글이 있을 때만
summary: "1~2문장 핵심 메시지"
math: true  # 수식이 있을 때만
sidenotes: true  # 항상 넣는다
---

## 결론 (핵심 주장 1~2문장)
## 왜 그런가 (근거와 맥락)
## 구체적으로 (상세 분석)
## 그래서 (실전 적용)
```

위 섹션 제목은 주제에 맞게 변형하되 결론이 맨 앞에 오는 두괄식 구조를 지킨다. CJK 볼드/이탤릭 깨짐과 `~` 이스케이프는 `blog-publish` 「마크다운 렌더링 함정」을 따른다(발행 스크립트가 자동 검증).

### 시청각 자료와 커버 선택

- 기술 파이프라인이나 시각 결과물을 다루는 글은 시청각 자료를 넣으며, 글 전반부에만 몰리지 않게 본문에서 참조하는 모든 프로젝트에서 균형 있게 수집한다.
- **커버 기본값**: 치비 서소영 라인아트(`blog-images` 「치비 서소영 삽화」). 수묵화나 `cover-image-maker`는 기본값으로 쓰지 않으며 사용자가 별도 화풍이나 원문 이미지를 명시한 경우에만 따른다. 치비가 아닌 화풍이나 HTML 시각 자료의 배색은 `blog-images` 「색과 빛」을 따른다.
- **본문 이미지**: 주장을 직접 뒷받침하는 원자료 도표, 스크린샷, 사진을 우선한다. 원자료가 없거나 상황 설명이 필요할 때만 치비 삽화를 추가한다(적합한 원자료가 있는 절에 장식용 치비 추가 금지). 주요 H2 기준으로 배치하되 같은 논점의 인접 두 절은 한 장으로 묶을 수 있다.
- **원자료 표기와 수치**: 모든 외부 자료의 `<figcaption>`에 출처 링크와 저작권자 또는 라이선스를 명기하고, 원본의 기간, 단위, 범례, 전망치 표기를 보존한다. 숫자는 생성 이미지로 그리지 않고 HTML 표나 마크다운 표로 제공하며 실적과 계획치를 명확히 구분한다.
- **도표 해석 원칙**: 도표가 핵심 논거일 때 본문은 해석을 쓰고, 도표에 이미 적힌 수치를 문장으로 반복 낭독하지 않는다.
- **R2 업로드와 중복 방지**: 스테이징과 R2 업로드(`<media-bucket>`, git 미추적), 소넷 서브에이전트 수집 위임은 `blog-images` 「원문 이미지 인용」을 따른다. 커버는 `cover.image`, `cover.alt`, `images` 첫 항목에 등록하고 본문에는 중복 삽입하지 않는다.

### 화자와 에디토리얼 원칙

초안을 쓰는 동안 화자 설정, 「손」과 「대화」 자세, 인사이트 평가 보정, 에디토리얼 원칙 0~10을 아래 정본대로 따른다.

```link
include: insight-editorial
```

원칙 10의 삭제 후보와 삭제 검사는 아래 절이 정본이다.

```link
include: prose-fingerprint
section: "팽창 지문: 덜어내는 쪽"
note: 원칙 10의 삭제 후보 (a)~(f)와 삭제 검사
```

## Phase 2: 첫 번째 거울 (내용 검증, `content-validator`)

```python
Agent(
    description="내용 통찰과 논리 검증",
    subagent_type="content-validator",
    prompt=f"초안 경로: {draft_path}\n호출 경로: {trigger_source}\n대상 독자와 배경지식: {target_reader}\n소스 자료 경로: {source_paths}\natom compile_subtree(node_id=\"<PRIVATE_NODE_ID>\", depth=0)의 독자 이해 원칙을 읽고, 핵심 주장에 필요한 배경, 용어, 사례 및 근거와 추론이 본문에 충분히 설명됐는지 확인한다. 누락 대목과 필요한 보완을 별도로 보고한다."
)
```

- **통과 기준**: 5개 항목(통찰 유의미성, 논리 정합성, 근거 뒷받침, 사고 영향력, 두괄식 구조) 평균 **4.0/5 이상** AND 독자 이해 원칙상 필수 설명 누락 0건. 미달 시 보완 후 재위임한다.
- 이 게이트는 정확성 점수이므로 4.0을 넘겨도 원칙 10(밀도)은 별도로 본다.

## Phase 3: 두 번째 거울 (에디토리얼 검증, `editorial-validator`)

```python
Agent(
    description="에디토리얼 8개 항목 검증",
    subagent_type="editorial-validator",
    prompt=f"초안 경로: {draft_path}"
)
```

- **통과 기준**: 8개 중 **6개 이상 pass**. fail 항목 수정 후 재위임한다. 원칙 8, 9, 10(목소리와 밀도)은 Phase 3.5에서 다룬다.

## Phase 3.5: 세 번째 거울 (외부 세션 적대적 피어 리뷰)

```link
call: insight-peer-review
when: Phase 3을 통과한 초안을 빈 컨텍스트 세션에 맡길 때
```

- **통과 기준**: *미흡* 또는 *보통* 진단 항목을 **모두** 갱신한 뒤 Phase 3.7로 진행한다. *단단* 9/9면 즉시 진행하며, 분류나 표, 시각 같은 큰 골격이 바뀌었으면 Phase 3.5를 한 번 더 권유한다.

## Phase 3.7: 문장 게이트 (`sentence-gate`)

Phase 3.5 통과 후 `sentence-gate` Pass 0부터 Pass 3까지 순서대로 수행한다.

```link
call: sentence-gate
when: Phase 3.5를 통과한 초안에 문장 게이트를 돌릴 때
```

인사이트 아티클은 `sentence-gate` 「갈래별 매개변수」 표의 인사이트 아티클 열을 따른다. 3패스 확률 검사의 `--draft`는 `.local/tmp/{slug}.md`이고, 2패스 낭독 세션은 Phase 3.5 피어 리뷰 세션과 다른 새 세션으로 띄운다.

## Phase 4: 사용자 퇴고

검증을 통과한 초안을 `.local/tmp/{slug}.md`에 저장해 제시하고, 사용자의 `원문 -> 수정` 피드백을 반영한다. 사용자 판단이 최종 권위이므로 Phase 2~3 재검증은 하지 않는다.

- **미리보기와 코멘트**: Hugo가 없는 노드에서는 `html-publish --draft`로 올려 검토받고, pages API `/api/annotations/{page-id}`에서 코멘트를 읽는다(`page-id`는 해당 리비전 HTML 안의 `/api/annotations/` 링크에서 확인, 이전 리비전 포함 확인).



- **사용자 퇴고 문장 보호**: 아래 정본 절을 따른다.

```link
include: sentence-gate
section: "사용자 퇴고 문장 보호"
```

## Phase 4.5: 치비 커버와 본문 시각 자료

```link
call: generate-chibi-seosoyoung
when: 치비 커버와 본문 삽화를 만들 때
```

1. `blog-images` 「치비 서소영 삽화」대로 정본 화풍 참조와 캐릭터 기준을 확인한다.
2. 커버 장면은 글 전체 핵심 상황을 설명한다. 본문 치비는 원자료만으로 설명하기 어려운 절에 구체적 행동과 소품으로 추가하며 같은 포즈를 반복하지 않는다.
3. 생성 시 치비 스킬의 정본 화풍 참조, 드라이런, 모델 확인 절차를 따르고 실제 사용한 도구와 모델만 기록한다.
4. 생성 이미지와 원자료 이미지를 모두 직접 열어 인물 일관성, 잘림, 가독성, 수치와 범례를 검수한다. 전망치를 실적으로 설명하지 않는다.
5. `blog-images` 「원문 이미지 인용」 절차로 R2에 올린다(기존 이미지 교체 시 다른 파일명).
6. 커버는 `cover.image`, `cover.alt`, `images`에 등록하고 본문에는 넣지 않는다. 본문 이미지는 해당 논점 직후에 한국어 `alt`와 함께 배치하고, 원자료 출처와 치비 생성 도구/스타일 참조를 각주에 남긴다.
7. 빌드 후 커버 중복, 본문 이미지, 표를 확인하고, 발행 후 공개 페이지의 커버와 OG URL, 이미지 응답을 확인한다.

## Phase 5: 퍼블리싱 (`publish_blog_post.sh`)

1. 최종 원고에 독자 이해 원칙을 재확인한다(Phase 2~3.5 이후 편집으로 필수 설명이 삭제됐는지 점검). 분량이나 문장 게이트 결과로 내용 확인을 대신하지 않는다. 사용자 퇴고 문장은 보호하며 없던 주장을 임의로 보강하지 않는다. 확인 결과는 작업 메모에 남긴다.
2. 세라피엘 화면 검수 요청에는 모바일 가독성 항목을 포함하고, `blog-publish` 「세라피엘 화면 검수 위임문」 틀(`section=posts`, `posts/{slug}/index.html`)을 쓴다.
3. 이미지는 발행 전 R2에 올려 둔다.
   ```bash
   cp .local/tmp/{slug}.md $BLOG_WT/content/posts/{slug}.md
   $AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/publish_blog_post.sh \
       {slug} "post: {제목 요약}" --section posts --blog-root "$BLOG_WT"
   ```
   검증 실패(종료 코드 2), 라이브 검증 404, `--no-push` 묶음 푸시는 `blog-publish`를 따른다.

### Phase 5 마무리: 발행 이력 등록 (필수)

PR 머지와 배포 확인 직후 `blog-history-record`를 발동해 `서소영의 서재 > 발행 이력`에 글 1편당 카드 1장을 남긴다. 카드를 만들지 못했으면 발행을 완료로 보고하지 않는다. 카드 본문에는 메타데이터만 담고(`발행 글` 정본 메타카드와 별개), 같은 글 개정 시 기존 카드에 개정 이력을 덧붙인다.

```link
call: blog-history-record
when: PR 머지와 배포 확인 직후, Phase 6 전
```

## Phase 6: 트위터 소개문 작성

퍼블리싱 직후 본문 컨텍스트가 살아 있는 상태에서 트위터 소개문을 제안한다.

```link
call: insight-intro-tweet
when: 퍼블리싱 직후 소개문을 제안할 때
```

## 기존 아티클 리포맷

1. `web-fetch` 또는 `curl`로 기존 HTML 다운로드 후 본문 추출, 마크다운 변환.
2. 결론을 맨 앞으로 끌어올리는 두괄식 재배치, 네비게이션과 푸터 제거, frontmatter 작성.
3. Phase 3.7, 4, 5를 수행한다. Phase 2~3.5는 기존 검증이 독자 이해 기준까지 충족하고 내용이 유지된 경우에만 생략한다. Phase 5 최종 내용 확인은 항상 유지한다.

## 파일 저장 위치

- 초안: `.local/tmp/{slug}.md`
- 최종: `$BLOG_WT/content/posts/{slug}.md`
- 이미지 스테이징: `$SCRATCH_WORKSPACE_DIR/.local/blog-images/{slug}/` -> R2 `images/{slug}/` (git 미추적)
- slug: 영문 kebab-case (예: `kelly-criterion-1956`)

## 태그, 카테고리, 시리즈

분류 정본은 아래 `blog-taxonomy`다. `subjects`의 상위 대분류가 `categories`이며 발행 스크립트 검증 (8)이 누락과 불일치를 막는다.

```link
include: blog-taxonomy
```

기존 태그 빈도 확인:

```bash
python3 $AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/list_existing_tags.py --top 80
```

### 카테고리 및 장르 태그 선택

- `categories`는 형식이 아니라 주제 6종 중 하나를 `blog-taxonomy` 경계 규칙으로 고르고, 그 하위 `subjects` 하나를 적는다.
- 형식(장르)은 태그로 남긴다: `논문 리뷰`(단일 논문이 중심축), `에세이`(자기 관찰이나 메타 성찰 중심, 예: `거울 앞에서` 시리즈).
- 폐기 카테고리(`인사이트`, `논문 소화`, `에세이`, `다이제스트`, `AI 인사이트`, `게임 산업 인사이트`, `AI 도구`, `AI`)는 새 글에 절대 쓰지 않는다.

### `에디토리얼` 태그

- **부여**: 사용자의 직관이 출발점이거나, 적대적 비평/편집 방향 피드백이 논지를 형성했거나, 대화에서 논지가 발전, 변형된 경우.
- **미부여**: 서소영이 독립 분석해 작성했거나 사용자 퇴고가 문장 수정 수준에 그친 경우.
- 퍼블리싱 시점에 사용자에게 부여 여부를 확인한다.

