---
title: catalog-creator
description: '에이전트 > 공통 > catalogs에 직교(orthogonal) 또는 번들(bundle) 도메인 카탈로그를 신설, 수정하거나,
  기존 스킬에 내장된 참조표를 카탈로그로 분리하고 1차 태그 가산점 + Jev 전체 카탈로그 매칭을 검증한다. "카탈로그 추가", "create-catalog",
  "카탈로그 분리" 요청 시 사용한다.

  '
tags:
- skill-entry
- catalog-creator
- skill-body
source_path: skills/catalog-creator
id: pub_426f84ef5440
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.567Z'
---

# catalog-creator (create-catalog)

`에이전트 > 공통 > catalogs` ([catalogs](../catalogs/index.md)) 아래에 직교(`orthogonal`) 또는 배타 번들(`bundle`) 도메인 카탈로그를 신설하거나, 스킬 본문의 정적 참조표를 카탈로그로 분리하고 태그 정합성과 라우팅을 검증하는 절차다.

## 1. 정본 위치와 지원 스크립트

- **카탈로그 루트**: `에이전트 > 공통 > catalogs` ([catalogs](../catalogs/index.md)). `atom_contexts`에 상시 주입하지 않으며, `load_skill`의 `pick`/`include`, `match_skill_catalogs`, 검증 스크립트에서만 조회한다.
- **검증 스크립트**: `$AGENT_COMMON_FILES_DIR/skills/catalog-creator/scripts/catalog_check.py`. 스키마 정합성, 오버레이 바인딩(`bindings`), 스킬 본문 내장 참조표 분리 후보를 검사한다.

## 2. 분리 기준 (스킬 vs 카탈로그)

| 구분 | 절차 스킬 (`skills`) | 도메인 카탈로그 (`catalogs`) |
|---|---|---|
| **핵심 질문** | 어떤 순서로 실행하고 검증하는가 | 작업 중 어떤 선택지, 어휘, 시드, 디자인 토큰을 고르는가 |
| **내용 형태** | 단계별 절차, CLI/API 호출, 실패 복구, 검수 기준 | 샷/앵글 표, 표정 표, 조명, 팔레트, 캐릭터 시드, 디자인 토큰 |
| **재사용 단위** | 단일 워크플로우 실행 | 여러 스킬(이미지, 영상, 웹, 문장 생성 등)의 직교 조합 |

스킬 본문에 10행 이상의 선택지 표나 1,500자 이상의 정적 프리셋/어휘 목록이 있으면 본문에 두지 않고 카탈로그로 분리한다. 카탈로그 본문도 LEAN 기준(현행 선택지와 계약만 작성, 배경 서사, 날짜, 카드 번호, 금지 문자 제외)을 따른다.

## 3. 카탈로그 엔트리 YAML 스키마 (depth-1 structure 카드)

`에이전트 > 공통 > catalogs` 바로 아래의 structure 카드 제목은 카탈로그 슬러그(예: camera-framing)로 짓고, 본문에는 마크다운 헤딩 없이 아래 순수 YAML을 적는다.

```yaml
description: >
  무엇을 선택하게 해 주는 카탈로그인지 한두 문장.
body_node_id: <depth-2 CATALOG.md 지식 카드의 node_id>
axis:
  - camera.shot-size
  - camera.angle
composition: orthogonal   # orthogonal(다축 동시 조합) | bundle(같은 축에서 1개만 배타 선택)
applies_to:
  media: [still, video]   # still | video | html | prose | audio | code
  operations: [plan, generate, edit] # plan | generate | edit | style | classify | publish | review
provides_input: [prompt_cues, image_refs] # prompt_cues | image_refs | tokens | css_vars | html_scaffold | taxonomy_rules | frontmatter_values
sample_cues:
  - Low Angle Shot
  - Over-the-Shoulder Shot (OTS)
  - Telephoto lens 85mm
shards:                   # 선택: 본문이 12KB를 넘을 때 하위 샤드 분할
  - name: shard-slug
    node_id: <하위 샤드 카드의 node_id>
    cues: [키워드1, 키워드2]
bindings:                 # 선택: 특정 캐릭터/화풍 카탈로그가 범용 카탈로그의 항목을 시트 좌표로 오버레이할 때
  - target_catalog: character-acting
    target_axis: subject.expression
    sheet_template: references/facs/{style}-facs-12.png
    grid: 4x3
```

### 조합 방식(`composition`) 결정 기준

- **`orthogonal`**: 카메라 샷, 앵글, 표정, 고개 각도, 조명처럼 다른 축과 동시에 하나씩 골라 합성할 수 있는 카탈로그.
- **`bundle`**: 인물 정본, 배색 프리셋, HTML 디자인 시스템처럼 한 장면이나 문서에서 하나만 골라야 일관성이 유지되는 카탈로그.

## 4. `pick` 블록이 카탈로그를 고르는 규칙

고르는 순서, bundle과 샤드 처리, 실패 동작은 링크 블록 정본의 pick 절을 따른다.

```link
include: skill-link-blocks
section: "pick"
```

## 5. 생성 및 검증 절차

1. 정적 참조표를 정리해 `에이전트 > 공통 > catalogs` 아래에 depth-1 `structure` 카드와 depth-2 `CATALOG.md` 카드를 만든다.
2. 기존 스킬에서 분리한 경우 원래 본문의 중복 표를 지우고 그 자리에 링크 블록(`include` 또는 `pick`)을 둔다. 새 축을 만들었으면 해당 축을 선택할 스킬 본문에 `pick` 블록을 추가한다. 스킬과 카탈로그 본문에는 다른 스킬이나 카탈로그의 `node_id`를 적지 않는다.
3. 전체 태그 스캔과 스키마 검증을 실행한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/catalog-creator/scripts/catalog_check.py" --scan-all
```

4. 블록을 둔 스킬을 `mcp__soulstream__load_skill(name, intent=<대표 요청 1문장>)`으로 호출해 `links`의 선택과 제외 사유를 확인한다.
5. 레지스트리 린트(`skill-creator` 「서소영 환경 규약」의 「등록과 개정 뒤 검증」)를 실행해 W105(`sample_cues` 불일치), E009(카탈로그 없는 `pick` 축), E008(`include` 절 제목 불일치)가 없는지 확인한다. 축 이름이나 절 제목을 바꾸면 참조 스킬도 함께 갱신한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-creator/scripts/skill_lint.py" --out "$SCRATCH_WORKSPACE_DIR/.local/tmp/skill-lint.md"
```

레지스트리 주간 점검은 skill-registry-review, 여러 스킬에서 참조표를 빼고 블록을 재연결하는 묶음 작업은 skill-refactor가 맡는다.

