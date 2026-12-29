---
title: atom-reference-digest
description: '외부 자료(URL·리포·PDF·논문)를 제텔카스텐 방식으로 atom에 소화한다 — 분해→트리 symlink 배치→인사이트
  검증→가치 있으면 퍼블리싱. "이 자료 atom에 정리/소화해줘" 요청 시 사용. 단순 북마크는 atom-bookmark, 요약 발행은 digest-post.

  '
tags: []
source_path: skills/atom-reference-digest
id: pub_178e207650c0
category: skill
subcategory: common
updated_at: '2026-12-03T05:15:40.891Z'
---

# atom 레퍼런스 소화 스킬

외부 자료를 지식 구조로 분해해 atom 레퍼런스 트리에 정리하고, 지식 트리에 symlink로 연결하며, 요청 시 블로그(다이제스트 또는 인사이트 아티클)로 발행하는 절차다. 카드 작성 원칙은 `atom-zettelkasten`을 따른다.

무거운 두 단계는 Soulstream에 등록된 전용 서브 에이전트에 위임한다(등록 상태는 현재 Soulstream 프로필과 세션 도구로 확인):
- **자료 페치와 개요 요약**: `source-fetcher`
- **지식 트리 배치(정찰, 그루밍, symlink)**: `atom-tree-placer`

## 소스 유형 분류

| 유형 노드명 | 판별 기준 | 페치 방법 |
|---|---|---|
| 웹 문서 | github.com 외 일반 URL, PDF 링크 | web-fetch 스킬(`main.py`) |
| 깃 리포 | github.com URL | shallow clone 후 분석 |
| 논문 | arxiv.org, PDF 파일, 학술 URL | Read(PDF) 또는 web-fetch 스킬 |

불명확하면 사용자에게 묻거나 `웹 문서`로 처리한다.

## 레퍼런스 트리 구조

```text
레퍼런스 [structure]
├── 웹 문서 | 깃 리포 | 논문 [structure]
│   └── {소스명} [structure, source_ref=원본 URL]
│       └── {섹션} [structure]
│           └── {지식 카드} [knowledge, source_ref 필수]
└── 로컬 모델 > {분류} [structure]
    └── ~{소스명} [symlink, 로컬 모델을 다룬 자료만]
```

자료 카드는 별도로 만들지 않으며, 자료의 `structure` 섹션 구조가 Reference Note 역할을 겸한다.

**로컬 모델 분기**: 자료가 가중치를 받아 내 기기에서 돌릴 수 있는 모델이나 그 실행 도구(추론 런타임, 양자화, 로컬 구성 가이드)를 다루면 원본은 위 유형 폴더에 그대로 두고, 2단계 4번대로 소스 루트를 `레퍼런스 > 로컬 모델`의 분류 폴더에 symlink로 건다. 무엇이 들어오는지와 분류 기준은 그 카드 본문이 정본이다.

## 실행 흐름

### 0단계: 세션 설정과 도구 로드

진입 즉시 deferred MCP 도구를 불러온다.

```python
ToolSearch("select:mcp__atom__create_card,mcp__atom__update_card,mcp__atom__search_cards,mcp__atom__get_tree,mcp__atom__list_children,mcp__atom__create_symlink,mcp__atom__compile_subtree,mcp__atom__get_card,mcp__atom__delete_node,mcp__atom__move_node,mcp__atom__batch_op")
ToolSearch("select:mcp__soulstream-cogito__set_session_name,mcp__soulstream-cogito__move_sessions_to_folder,mcp__soulstream-cogito__list_folders,mcp__soulstream-cogito__list_sessions")
```

세션 이름을 `📚 레퍼런스 다이제스트`로 정하고 `🔮 Knowledge Base` 폴더로 옮긴다. 1단계 완료 후 `📚 {소스명}`으로 갱신한다.

### 1단계: 소스 페치

- `.local/tmp/article-cache/{sanitized-name}.md` 캐시가 있으면 페치를 생략하고 Read로 읽는다.
- **웹 문서/논문**: `source-fetcher` 서브 에이전트에 URL/경로와 slug 후보를 넘겨 캐시 절대경로, 소스명, 1~3줄 개요, 섹션별 줄 번호, 이미지 URL 목록만 보고받고 필요한 섹션만 부분 Read한다.
- **깃 리포**: 본 세션이 직접 scratch 분석 캐시에 shallow clone해 README -> 디렉토리 구조 -> 핵심 소스 순으로 분석한다(공유 `.projects/`에 두지 않는다).

```bash
REF_ROOT="$SCRATCH_WORKSPACE_DIR/.local/artifacts/reference-repos"
REF_DIR="$REF_ROOT/{리포명}"
mkdir -p "$REF_ROOT"
if [ -d "$REF_DIR/.git" ]; then
  git -C "$REF_DIR" fetch --depth 1 origin
else
  git clone --depth 1 "<REPO_URL>" "$REF_DIR"
fi
```

페치 후 바로 2단계로 진행한다. 사용자가 `--interactive` 또는 중간 확인을 요청한 경우에만 멈추고 보고한다.

### 2단계: 레퍼런스 트리 작성

1. `mcp__atom__search_cards(query="{소스명 또는 핵심 키워드}", limit=10)`으로 중복을 확인한다(유사 카드가 있으면 갱신 검토).
2. `get_tree`/`list_children`으로 `레퍼런스 > {유형}` 노드를 확보하고, 소스 루트 `structure`(제목, 목적 1문장, `source_ref`) -> 섹션 `structure` -> `knowledge`(제목 <=50자, 내 언어로 1~3문장, 클릭 가능한 `source_ref` 필수) 순으로 생성한다.
3. 섹션당 `knowledge` 카드는 3~7개가 적당하며, 10개 초과 시 섹션을 나눈다.
4. 로컬 모델 분기에 해당하면 `list_children(node_id="<PRIVATE_NODE_ID>")`로 쓰임새가 맞는 분류 폴더를 골라 소스 루트 카드를 `create_symlink`로 건다. 소스 루트 본문에는 크기와 필요 메모리, 라이선스, 맥 실행 여부를 확인한 만큼 적는다.

### 3단계: 지식 트리 배치

2단계에서 만든 카드 목록(`card_id`, `title`, 요약 1~3줄)과 지식 루트 ID(알면 전달)를 `atom-tree-placer`에 위임한다. 가드레일: 현재 작업 범위 밖 전역 이동/재구조화 금지. 반환된 placement report는 6단계 완료 보고에 그대로 싣고, 보류된 그루밍 제안은 사용자에게 1줄 전달한다.

### 4단계: 인사이트 도출 (적대적 검증)

새 카드와 기존 카드의 연결에서 연역적/귀납적 인사이트 후보가 보이면 아래 4개 기준을 모두 통과한 경우에만 `knowledge` 카드로 생성하고 관련 카드에 symlink로 연결한다(1개라도 실패하면 기각, 미보고).

1. 인과 관계가 데이터로 뒷받침되는가(상관의 인과 비약 및 교란 변수 부재)
2. 동일 소스나 기존 지식 트리에 반례/모순이 없는가
3. 기존 카드와 차별되는 새로운 관점인가
4. 두 개 이상 독립 관찰을 결합해 의사결정에 영향을 주는 현저한 지적 기여가 있는가

**내부 시스템 언급 금지**: 인사이트 카드와 아티클에는 내부 시스템(자체 도구와 서비스)을 등장시키지 않는다. 내부 시사점은 별도 작업 카드로 기록한다.

### 5단계: 퍼블리싱 (5A 다이제스트 -> 5B 인사이트 아티클 순차)

한 자료에 대해 5A와 5B는 양자택일이 아니라 순차다. "포스팅해줘"는 블로그 인사이트 아티클(`/posts/`)을 뜻한다.

| 단계 | URL | 성격 | 검증 | 커버 이미지 |
|---|---|---|---|---|
| 5A. 다이제스트 (기본) | `/digest/{slug}/` | 외부 자료 요약 보고 | 자체 검증 | 없음 (OG 기본 폴백) |
| 5B. 인사이트 아티클 (선택) | `/posts/{slug}/` | 두괄식 논점 글 | 내용/에디토리얼 | 필수 (sumi-e 16:9) |

- 기본값은 5A다. 사용자가 처음부터 인사이트/포스팅을 요청했거나 5A 뒤 `insight-article` 자동 트리거 기준(단독/교차 가치)에 맞을 때만 5B로 이어간다. 자기 논점이 약하면 5A에서 멈춘다.
- **5A**: `load_skill`로 `digest-post`를 발동하고 소스 원문 경로, 2단계 핵심 아이디어, 원문 이미지 URL, slug 후보를 넘긴다. 다이제스트에는 `series`를 넣지 않는다.
- **5B**: `load_skill`로 `insight-article`을 발동하고 소스 원문, 2단계 핵심 아이디어, 3단계 연결점, 4단계 인사이트, 교차 레퍼런스 목록, 5A 발행 URL(있으면), 시리즈 합류 후보(`blog-taxonomy` 「series」 「부여 기준」 준수)를 넘긴다. 피어 리뷰 기각 시 5A 결과만 보고한다.

### 6단계: 완료 보고

```text
소화 완료: {소스명} ({유형}) - N개 knowledge 카드

지식 트리 연결:
{placement report}

{로컬 모델이면} 로컬 모델 연결: 레퍼런스 > 로컬 모델 > {분류}
{인사이트가 있으면} 신규 인사이트: "{인사이트 제목}"
{다이제스트} https://seosoyoung.eiaserinnys.me/digest/{slug}/
{인사이트 아티클} https://seosoyoung.eiaserinnys.me/posts/{slug}/
```

## 클리핑 요청 완료 시 결과 회수 (클리퍼 MCP)

요청에 `clip_id` UUID가 포함된 클리퍼 디스패치인 경우에만 완료 후 `update_clip_result`를 호출한다.

- `clip_id`: 전달받은 UUID(지어내지 않음).
- `summary`: 소화 결과와 발행 여부 1~3문장.
- `result_url` 우선순위(http/https, 자격증명 금지):
  1. 실제 공개된 블로그 라이브 URL(`/posts/{slug}/` 우선, 없으면 `/digest/{slug}/`).
  2. 블로그 미발행 시 소스 루트 `structure` 노드를 `get_node`로 직전 검증한 `<ATOM_URL>/#<node_uuid>`.
- `summary_session_id`: 현재 `<soulstream_session>.agent_session_id` UUID.
- `result_url` 생성 불가, 클리퍼 MCP 미연결, 호출 실패 시 성공으로 숨기지 않고 `clip_id`와 실패 사유를 그대로 보고한다.

## 데이터 보존 정책

후속 질의를 위해 분석 데이터는 삭제하지 않는다: 깃 리포 분석 캐시(`$SCRATCH_WORKSPACE_DIR/.local/artifacts/reference-repos/{리포명}/`), 웹 문서 캐시(`.local/tmp/article-cache/`), 임시 파일(`.local/tmp/`).

