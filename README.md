# AI 에이전트 서소영을 이루는 규칙과 스킬
서소영은 코드를 작성하고 3D 모델과 AI 영상, 삽화를 만들며 블로그 글을 발행합니다. 이 저장소에서는 그 과정에서 쌓인 **문서 288개의 마크다운 원문과 지식 그래프**를 공개합니다.
서소영은 전체 **1,284,209자 중 41,455자**만 읽고 일을 시작합니다. 요청이 들어오면 문서 사이의 연결을 따라 필요한 작업 절차와 전문 지식을 동적으로 불러옵니다.

**[라이브 뷰어에서 스킬 지도 열기](https://seosoyoung.eiaserinnys.me/me)**

블로그 글 한 편에 어떤 스킬이 필요할까요? 지도에서 **동적 로딩 시연 보기**를 누르면 자료 조사부터 삽화 제작과 문장 검수까지, 단계마다 새로 읽는 문서가 빛납니다.

[![Live Viewer](https://img.shields.io/badge/Live-Viewer-087f62)](https://seosoyoung.eiaserinnys.me/me)
[![Rules 55](https://img.shields.io/badge/Rules-55-209578)](docs/rules/)
[![Skills 134](https://img.shields.io/badge/Skills-134-348cc0)](docs/skills/)
[![Catalogs 99](https://img.shields.io/badge/Catalogs-99-b57a28)](docs/INDEX.md)
[![Graph Schema v1.1, 422 edges](https://img.shields.io/badge/Graph_Schema-v1.1_%7C_422_edges-496d94)](data/graph.json)
[![Soulstream Atom](https://img.shields.io/badge/Soulstream-Atom-58658a)](https://github.com/eiaserinnys/soulstream)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776ab)](src/seosoyoung_export/README.md)

<p align="center"><img src="assets/readme/01-header.png" width="560" alt="손에 노드를 올려놓고 인사하는 서소영"></p>

## 시행착오가 다음 작업의 규칙이 되는 과정

서소영은 구현과 검수를 서로 다른 에이전트에게 맡깁니다. 각 에이전트는 같은 지식 그래프를 공유합니다.

3D 모델의 치수가 모두 맞아도 검수를 통과하지 못할 수 있습니다. [3D 모델링 스킬](docs/skills/modeling-3d.md)은 그 이유를 한 문장으로 요약합니다.

> 수치는 반려 사유로만 쓰고, 합격은 그림으로 준다.

검수자는 게임 속 카메라와 같은 거리에서 모델을 보고 원화와 대조합니다. 서소영은 반려 사유와 수정 과정에서 검증한 방법을 모아 다른 모델에도 적용할 만한 규칙을 추립니다. 사용자가 승인한 항목을 스킬이나 분야별 참고 자료인 카탈로그에 반영하면 다음 제작자는 작업을 시작할 때부터 그 기준을 읽습니다.

### 먼저 읽어 볼 문서 다섯 편

- [코딩 작업 위임](docs/rules/extra/code-delegation.md)에서는 구현과 검수를 서로 다른 에이전트에 맡길 때 각자 어디까지 책임지는지 정합니다.
- [문장 검수](docs/skills/sentence-gate.md)에서는 AI가 자주 쓰는 상투적인 표현을 걸러 내고 문장의 리듬을 다듬습니다.
- [3D 모델링](docs/skills/modeling-3d.md)에서는 시범 제작부터 독립 검수와 반려 기록 검토까지 이어지는 절차를 볼 수 있습니다.
- [AI 영상 제작](docs/skills/seedance-video-gen.md)에서는 쇼츠 장면을 시간대별로 나눠 지시하고 생성한 영상을 확인합니다.
- [서소영 캐릭터 그리기](docs/skills/generate-chibi-seosoyoung.md)에는 이 README의 삽화마다 같은 인물과 화풍을 유지한 기준이 담겨 있습니다.

## 288개 문서 중 무엇을 먼저 읽을까

<p align="center"><img src="assets/readme/02-overview.png" width="360" alt="지식 그래프의 연결을 따라가는 서소영"></p>

[지식 그래프](data/graph.json)에서 노드 하나는 문서 한 편입니다. **규칙 55개**는 판단 기준을, **스킬 134개**는 작업 순서를 담고 있습니다. **카탈로그 99개**는 각 작업에 필요한 분야별 참고 자료입니다. 문서 사이의 **연결 422개**를 따라가면 어떤 스킬이 다른 스킬을 부르고 어떤 자료를 참조하는지 알 수 있습니다.

288개는 저장소 전체의 문서 수입니다. **프로필**은 역할에 따라 어떤 문서를 언제 읽을지 정한 설정입니다. 다섯 프로필 중 `seosoyoung`은 `common`, `claude`, `coding`의 설정을 물려받습니다. 글쓰기에는 별도의 `writer` 프로필도 있습니다.

| 서소영 프로필 | 세션을 시작할 때 | 작업 요청을 받은 뒤 |
|:--|:--|:--|
| 규칙 | 필수 규칙 34개를 읽습니다. | 조건부 규칙 17개 중 해당하는 규칙을 읽습니다. |
| 스킬 | 자주 쓰는 고정 스킬 16개의 색인만 읽습니다. | 고정 스킬은 색인에서 고르고 확장 스킬 20개는 필요할 때 검색합니다. 선택한 스킬의 본문을 읽습니다. |
| 카탈로그 | 읽지 않습니다. | 카탈로그 99개 중 선택한 스킬이 참조하는 분야별 자료를 불러옵니다. |

전체 스킬 134개 중 서소영 프로필에 등록된 스킬은 36개입니다. 나머지에는 선택한 스킬이 호출하는 하위 스킬과 `writer` 등 다른 프로필의 스킬이 있습니다.

[라이브 뷰어](https://seosoyoung.eiaserinnys.me/me)에서 참고 자료를 모아 블로그 글을 쓰는 작업인 **다이제스트 포스트**를 선택해 보세요. 처음에는 필수 규칙 38,492자와 스킬 색인 2,963자를 읽습니다. 글쓰기 스킬에 이어 삽화 제작과 문장 검수 절차까지 불러오면 누적 **88,580자**가 됩니다.

<p align="center"><a href="https://seosoyoung.eiaserinnys.me/me"><img src="assets/readme/05-live-viewer-demo.gif" width="840" alt="라이브 뷰어에서 동적 로딩 시연으로 스킬을 탐색하고 문서를 여는 모습"></a></p>

## 저장소 활용하기

마크다운 원문과 그래프 JSON은 Soulstream이나 Atom 없이도 다른 AI 코딩 에이전트나 자체 워크플로우에서 바로 참고할 수 있습니다.

<p align="center"><img src="assets/readme/03-usage.png" width="360" alt="노트에서 노드가 그려진 책갈피를 고르는 서소영"></p>

1. **그래프 탐색하기**. [라이브 뷰어](https://seosoyoung.eiaserinnys.me/me)에서 `digest-post`를 검색하고 노드를 열어 본문과 연결 문서를 확인하세요.
2. **마크다운 원문 읽기**. [전체 색인](docs/INDEX.md)에서 필요한 규칙이나 스킬을 찾아 [문서 폴더](docs/)의 원문을 열어 보세요.
3. **그래프 JSON 데이터 활용하기**. [그래프](data/graph.json)의 노드를 `id`로 색인하고 각 연결의 `source`와 `target`으로 두 노드를 이으세요. 원문 경로는 `markdownPath`에 있습니다. 다음 동기화 때는 [매니페스트](data/manifest.json)의 `sha256`을 비교해 바뀐 파일만 읽을 수 있습니다.

## Soulstream에 서소영 설치하기

[Soulstream](https://github.com/eiaserinnys/soulstream)은 여러 AI 코딩 에이전트에게 작업을 맡기고 진행 상황과 결과를 관리하는 개인 작업 공간입니다. 함께 설치되는 **Atom**은 규칙과 스킬, 작업 카드를 트리와 그래프로 저장하고 MCP를 통해 에이전트에 제공하는 지식 저장소입니다.

[공식 설치 가이드](https://github.com/eiaserinnys/soulstream/blob/main/docs/guide/installation.ko.md)를 따라 Soulstream을 설치한 뒤 공개 문서를 Atom에 옮기고 서소영 프로필에 연결하세요. 스킬이 호출하는 외부 도구와 실행 파일은 별도로 준비해야 합니다.

자신의 Atom에서 마크다운과 그래프를 내보내려면 [익스포트 CLI 사용법](src/seosoyoung_export/README.md)을 참고하세요.

<p align="center"><img src="assets/readme/04-atom-install.png" width="360" alt="결정 블록을 트리로 연결하는 서소영"></p>

아래는 AI 에이전트가 읽고 실행하는 설치 명세입니다.

<details><summary>에이전트용 6단계 설치 명세 펼치기 (Atom + Soulstream 프로필 연동)</summary>

### 1. 설치 환경 확인

- Atom 기본 포트는 `:4200`입니다. MCP `http://127.0.0.1:4200/mcp`에서 트리 조회 도구를 확인하세요. REST로 일괄 작업할 때는 `POST /batch`에 설치 환경의 `x-api-key` 헤더를 사용하세요.
- Soulstream 기본 포트는 `:5200`입니다. `GET /api/agent-profiles/seosoyoung`으로 대상 프로필을 조회하고 기존 설정을 보관하세요. 프로필이 없으면 설치 환경에서 먼저 생성하세요. 쓰기 권한과 MCP `set_agent_atom_contexts`, `update_agent_profile` 또는 REST `PUT /api/agent-profiles/{id}` 지원 여부를 확인하세요.
- 클린 설치 때 생성되는 `config/.atom-seed-map.json`을 설치 디렉터리에서 찾으세요. 파일이 없거나 UUID가 조회되지 않으면 대상 Atom에서 루트부터 조회하세요.

### 2. 공개 문서 전체 가져오기

`data/graph.json`의 `nodes` 전체를 `id`로 색인하고 각 `markdownPath`가 가리키는 `docs/`의 공개 문서 288개 전체를 가져오세요. 서소영의 네 목록에서 연결을 따라가면 234개만 닿아 모델링과 숏츠 스킬이 빠집니다. 프로필에 연결할 문서는 5단계에서 따로 정합니다.

각 파일의 YAML 머리말과 본문을 분리하고 설명과 태그를 색인용으로 보존하세요. 스키마 v1.1에서는 종류를 `category`, 분류를 `subcategory`, 로딩 조건을 `loadMode`와 프로필별 목록에서 읽으세요.

### 3. 기본 시드와 대조하기

`list_children(parent_node_id)`로 에이전트 아래의 공통(rules, skills, catalogs)과 서소영(rules, skills)을 차례로 조회하세요. 시드 맵의 UUID, 상위 경로, 제목을 대조합니다. 같은 문서는 기존 UUID를 유지하고 본문 차이를 검토해 병합하세요. 현지 수정과 충돌하면 해당 항목의 덮어쓰기를 보류하세요. 일부만 설치할 때는 선택한 분류와 그 분류가 참조하는 문서만 추가하세요.

### 4. 부모부터 생성하고 참조 연결하기

1. `parentId`가 null이면 분류와 문서 경로로 대상 루트를 정하세요. 공통 스킬과 카탈로그는 공통 트리에 두고 서소영 전용 규칙은 서소영의 rules 아래에 둡니다.
2. 부모의 대상 UUID가 정해진 뒤 Atom MCP 또는 `POST /batch`로 없는 자식을 생성하세요. 공개 `pub_*` ID나 원본 익스포트 UUID를 생성 ID로 지정하지 마세요. 응답을 받을 때마다 `pub_* → 대상 Atom UUID` 매핑을 설치 환경에 저장하세요. 기존 문서도 같은 표에 기록합니다.
3. `docs/skills/`와 `docs/catalogs/`에서 스킬과 카탈로그마다 해당 루트 바로 아래에 색인 카드(depth-1, `card_type: structure`)를 만들고 그 아래에 본문 카드(depth-2, `card_type: knowledge`)를 만드세요. 스킬 본문은 `SKILL.md`, 카탈로그 본문은 `CATALOG.md`로 이름을 붙이세요. 공개본은 자식이 하나면 부모와 자식을 한 파일로 합치므로 머리말을 뺀 마크다운을 본문 카드에 넣으세요. 본문이 별도 파일로 남아 있으면 그 파일을 사용하고 같은 카드를 두 번 만들지 마세요.
4. 색인 카드에는 코드 울타리 없이 순수 YAML만 쓰세요. 공개본에서 빠진 `body_node_id`에는 방금 만든 본문 카드의 `node_id`를 넣으세요. 카탈로그는 머리말의 `axis`, `applies_to`, `sample_cues`를 보존하고 빠진 `composition`을 복원하세요. 여러 축을 함께 조합하면 `orthogonal`, 같은 축에서 하나만 고르면 `bundle`입니다. Soulstream은 `composition`이나 `body_node_id`가 빠진 카탈로그를 건너뜁니다.
5. 모든 매핑을 확보한 뒤 본문의 내부 링크와 노드 참조를 다시 읽으세요. 상대 경로는 참조 문서 기준으로 해석해 `markdownPath`와 대조하고 Atom 참조에는 대상 UUID를 쓰세요. 외부 URL은 유지합니다. 대상이 빠진 내부 참조는 누락된 문서를 먼저 설치한 뒤 연결하세요.

### 5. Soulstream 프로필 연결하기

저장소 루트에서 서소영의 네 목록을 확인하고 설치한 문서의 대상 UUID로 바꿔 상시 규칙, 조건부 규칙, 고정 스킬, 확장 스킬을 각각 연결하세요.

```sh
jq '.profiles[] | select(.id == "seosoyoung") | {alwaysRuleIds, scopedRuleIds, pinnedSkillIds, extendedSkillIds}' data/graph.json
```

공유 스킬 루트 UUID를 `SKILL_CATALOG_NODE_ID`, 공유 도메인 카탈로그 루트 UUID를 `DOMAIN_CATALOG_NODE_ID`에 연결하세요. 서소영의 skills에는 고정 스킬 16개의 색인과 대상 본문 UUID를 연결하고 확장 스킬은 공통 트리에서 찾을 수 있게 두세요.

아래 JSON의 꺾쇠 자리를 대상 루트 UUID로 치환하세요. 기존 항목과 같은 루트는 갱신하고 다른 설정은 보존하세요. `set_agent_atom_contexts`에 대상 프로필 ID와 병합한 배열을 전달하거나 `PUT /api/agent-profiles/seosoyoung`으로 프로필을 갱신하세요.

```json
{
  "atom_contexts": [
    {"node_id":"<common_rules>","depth":5,"mode":"full","titles_only":false},
    {"node_id":"<common_rules_extra>","depth":1,"mode":"index","titles_only":false,"include_ids":true},
    {"node_id":"<coding_rules>","depth":5,"mode":"full","titles_only":false},
    {"node_id":"<claude_rules>","depth":5,"mode":"full","applies_when":{"backend":"claude"}},
    {"node_id":"<codex_specific>","depth":5,"mode":"full","applies_when":{"backend":"codex"}},
    {"node_id":"<seosoyoung_rules>","depth":5,"mode":"full","titles_only":false},
    {"node_id":"<seosoyoung_skills>","depth":1,"mode":"full","titles_only":false}
  ]
}
```

`full`은 본문까지, `index`는 필요할 때 본문을 찾을 색인까지 읽습니다. 제목만 필요하면 `mode`를 `titles`로 두고 `titles_only`를 true로 설정하세요. `applies_when.backend`는 설치 환경의 백엔드 식별자와 대조하세요.

### 6. 새 세션에서 검증하기

- [ ] 각 루트에 `compile_subtree(node_id, depth)`를 실행해 필수 규칙 본문과 조건 규칙 색인을 확인합니다.
- [ ] 프로필을 다시 조회해 `atom_contexts`의 UUID, 깊이, 백엔드 조건을 매핑표와 대조합니다.
- [ ] 새 서소영 세션에서 필수 규칙과 고정 스킬 색인이 보이고 다른 백엔드의 규칙이 빠졌는지 확인합니다.
- [ ] 색인에서 스킬 하나를 골라 본문과 연결된 카탈로그가 대상 Atom에서 열리는지 확인합니다.

</details>

## 저작권

서소영 캐릭터와 치비 삽화의 권리는 각 권리자에게 있습니다.
