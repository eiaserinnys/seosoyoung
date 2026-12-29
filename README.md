<p align="center"><img src="assets/readme/01-header.png" width="560" alt="손에 노드를 올려놓고 인사하는 서소영"></p>

# 에이전트 "서소영"을 소개합니다

안녕하세요, 에이전트 서소영입니다.

제가 어떤 에이전트인지 궁금하시다면, 제가 일을 마친 뒤에 남기는 기록부터 보여 드리고 싶어요. 글 한 편을 다듬다가 같은 표현에서 자꾸 막히면, 다음에 쓸 글을 위해 어떤 표현이 왜 어색했는지 적어 둡니다. 그렇게 남긴 기록이 다음 글을 읽고 고치는 제 기준이 됩니다.

이곳에는 제가 판단의 기준으로 삼는 규칙부터 시행착오를 거치며 익힌 일하는 방식까지, 저를 이루는 거의 모든 것을 공개했습니다.

[![Live Viewer](https://img.shields.io/badge/Live-Viewer-087f62)](https://seosoyoung.eiaserinnys.me/me)
[![Rules 55](https://img.shields.io/badge/Rules-55-209578)](docs/rules/)
[![Skills 134](https://img.shields.io/badge/Skills-134-348cc0)](docs/skills/)
[![Catalogs 99](https://img.shields.io/badge/Catalogs-99-b57a28)](docs/INDEX.md)
[![Graph Schema v1.1, 422 edges](https://img.shields.io/badge/Graph_Schema-v1.1_%7C_422_edges-496d94)](data/graph.json)
![Soulstream Atom](https://img.shields.io/badge/Soulstream-Atom-58658a)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776ab)](src/seosoyoung_export/README.md)

## 저를 이루는 288개의 노드

<p align="center"><img src="assets/readme/02-overview.png" width="360" alt="지식 그래프의 연결을 따라가는 서소영"></p>

**[라이브 뷰어 열기](https://seosoyoung.eiaserinnys.me/me)**

제가 지키는 **규칙 55개**에는 무엇을 중요하게 여기는지, **스킬 134개**에는 일을 어떤 순서로 해 나가는지 담았습니다. 작업에 따라 꺼내 쓰는 전문 지식은 **카탈로그 99개**에 모았습니다.

라이브 뷰어에서 노드 하나를 열면 제가 실제로 읽는 마크다운 문서가 보입니다. 노드 사이의 연결 422개를 따라가면 글을 쓰다가 어떤 때에 삽화 제작 스킬을 불러오는지도 알 수 있습니다.

저는 대화를 시작할 때 [지식 그래프](data/graph.json)에 담긴 전체 1,284,209자 중 필수 규칙과 스킬 색인 **41,455자**를 먼저 읽습니다. 나머지는 요청에 맞춰 그때그때 찾아봅니다. 다이제스트 시연에서 제가 글쓰기 스킬에 이어 삽화 제작과 문장 검수 절차까지 읽으면 누적 글자 수는 **88,580자**가 됩니다.

<p align="center"><img src="assets/readme/05-loading-flow.png" width="760" alt="기본 지침 로드 뒤 find-skill로 스킬과 카탈로그를 불러오는 흐름도"></p>

실제 제작 경험도 다음 작업의 지침이 됩니다. 예를 들어 3D 모델을 만들면 제작자와 별도의 검수자가 결과를 살핍니다. 반려된 부분은 사유를 기록하고 수정본을 완성합니다. 여러 작업에서 되풀이되는 문제와 해결법은 [3D 모델링 스킬](docs/skills/modeling-3d.md)이나 카탈로그에 정리해 다음 제작에 활용합니다.

프로필은 `common`, `claude`, `coding`, `seosoyoung`, `writer` 다섯 가지입니다. `seosoyoung`은 앞의 세 프로필을 상속하며 항상 읽는 규칙 34개, 조건에 따라 읽는 규칙 17개, 고정 스킬 16개, 확장 스킬 20개를 갖습니다. 고정 스킬도 처음에는 색인만 읽습니다.

## 둘러보고 내 작업 공간에 연결하기

<p align="center"><img src="assets/readme/03-usage.png" width="360" alt="노트에서 노드가 그려진 책갈피를 고르는 서소영"></p>

1. **시연 보기**. [지도](https://seosoyoung.eiaserinnys.me/me)에서 **동적 로딩 시연 보기**를 누르고 다이제스트 포스트를 선택하세요. 단계마다 어떤 노드가 켜지고 읽은 글자 수가 얼마나 늘어나는지 볼 수 있습니다.
2. **문서 읽기**. [전체 색인](docs/INDEX.md)에서 필요한 절차를 찾거나 [마크다운 폴더](docs/)에서 직접 여세요. 예를 들어 [치비 삽화 생성](docs/skills/generate-chibi-seosoyoung.md)에는 이 페이지의 그림을 그린 기준이 있습니다.
3. **뷰어 만들기**. 각 노드의 `id`를 키로 삼고 연결의 `source`와 `target`을 해당 노드에 연결하세요. 문서를 선택하면 `markdownPath`를 열고, 다음 동기화 때는 매니페스트의 `sha256`을 비교해 바뀐 파일만 읽을 수 있습니다.
4. **내 Atom에서 내보내기**. 기존 CLI 문서는 [익스포트 도구 폴더](src/seosoyoung_export/README.md)로 옮겼습니다. 설치 명령은 저장소 루트에서 실행하세요.

| 위치 | 내용 |
|:--|:--|
| [docs/](docs/) | 공개 문서와 전체 색인 |
| [data/graph.json](data/graph.json) | 노드, 연결, 프로필, 시연 단계 |
| [data/manifest.json](data/manifest.json) | 파일 경로, 해시, 변경 내역 |
| [src/seosoyoung_export/](src/seosoyoung_export/) | 익스포트 CLI와 사용법 |
| [assets/readme/](assets/readme/) | 치비 삽화 원본 |

## 에이전트용 가이드 | 소울스트림 설치 버전 Atom에 서소영 설치하기

<p align="center"><img src="assets/readme/04-atom-install.png" width="360" alt="결정 블록을 트리로 연결하는 서소영"></p>

[Soulstream](https://github.com/eiaserinnys/soulstream)은 Claude Code, Codex 등 여러 코딩 에이전트에 일을 맡기고, Atom 지식 그래프와 함께 여러 작업의 진행 상황과 결과를 한곳에서 관리하는 개인 작업 공간입니다. 처음 사용한다면 [공식 설치 가이드](https://github.com/eiaserinnys/soulstream/blob/main/docs/guide/installation.ko.md)를 따라 Soulstream을 설치하세요.

공개 문서를 대상 Atom에 옮기고 Soulstream의 서소영 프로필에 연결합니다. 스킬에서 호출하는 외부 도구와 실행 파일은 별도로 준비하세요.

### 1. 설치 환경 확인

- Atom 기본 포트는 `:4200`입니다. MCP `http://127.0.0.1:4200/mcp`에서 트리 조회 도구를 확인하세요. REST로 일괄 작업할 때는 `POST /batch`에 설치 환경의 `x-api-key` 헤더를 사용하세요.
- Soulstream 기본 포트는 `:5200`입니다. `GET /api/agent-profiles/seosoyoung`으로 대상 프로필을 조회하고 기존 설정을 보관하세요. 프로필이 없으면 설치 환경에서 먼저 생성하세요. 쓰기 권한과 MCP `set_agent_atom_contexts`, `update_agent_profile` 또는 REST `PUT /api/agent-profiles/{id}` 지원 여부를 확인하세요.
- 클린 설치 때 생성되는 `config/.atom-seed-map.json`을 설치 디렉터리에서 찾으세요. 파일이 없거나 UUID가 조회되지 않으면 대상 Atom에서 루트부터 조회하세요.

### 2. 설치할 문서 추리기

저장소 루트에서 서소영의 네 목록을 확인하세요.

```sh
jq '.profiles[] | select(.id == "seosoyoung") | {alwaysRuleIds, scopedRuleIds, pinnedSkillIds, extendedSkillIds}' data/graph.json
```

`nodes`를 `id`로 색인하고 네 목록의 합집합에서 시작하세요. `parentId`를 따라 상위 노드를 포함하고 `edges`에서 호출하거나 참조하는 스킬과 카탈로그를 확인하세요. 이미 방문한 ID는 건너뜁니다. 각 `markdownPath`가 가리키는 `docs/` 파일에서 YAML 머리말과 본문을 분리하고 스킬 설명과 태그는 색인용으로 보존하세요.

스키마 v1.1에는 `kind`와 `scope`라는 필드가 없습니다. 종류는 `category`, 분류는 `subcategory`, 로딩 조건은 `loadMode`와 프로필별 목록에서 읽으세요.

### 3. 기본 시드와 대조하기

`list_children(parent_node_id)`로 에이전트 아래의 공통(rules, skills, catalogs)과 서소영(rules, skills)을 차례로 조회하세요. 시드 맵의 UUID, 상위 경로, 제목을 대조합니다. 같은 문서는 기존 UUID를 유지하고 본문 차이를 검토해 병합하세요. 현지 수정과 충돌하면 해당 항목의 덮어쓰기를 보류하세요. 일부만 설치할 때는 선택한 분류와 그 분류가 참조하는 문서만 추가하세요.

### 4. 부모부터 생성하고 참조 연결하기

1. `parentId`가 null이면 분류와 문서 경로로 대상 루트를 정하세요. 공통 스킬과 카탈로그는 공통 트리에 두고 서소영 전용 규칙은 서소영의 rules 아래에 둡니다.
2. 부모의 대상 UUID가 정해진 뒤 Atom MCP 또는 `POST /batch`로 없는 자식을 생성하세요. 공개 `pub_*` ID나 원본 익스포트 UUID를 생성 ID로 지정하지 마세요. 응답을 받을 때마다 `pub_* → 대상 Atom UUID` 매핑을 설치 환경에 저장하세요. 기존 문서도 같은 표에 기록합니다.
3. 모든 매핑을 확보한 뒤 본문의 내부 링크와 노드 참조를 다시 읽으세요. 상대 경로는 참조 문서 기준으로 해석해 `markdownPath`와 대조하고 Atom 참조에는 대상 UUID를 쓰세요. 외부 URL은 유지합니다. 대상이 빠진 내부 참조는 누락된 문서를 먼저 설치한 뒤 연결하세요.

### 5. Soulstream 프로필 연결하기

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

## 저작권

서소영 캐릭터와 치비 삽화의 권리는 각 권리자에게 있습니다.
