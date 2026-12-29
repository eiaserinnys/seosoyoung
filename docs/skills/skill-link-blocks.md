---
title: skill-link-blocks
description: '스킬 본문의 링크 블록(call, include, pick) 문법과 load_skill이 블록을 푸는 방식(이름 찾기, 펼치는
  범위, 실패와 경고, links 읽기)의 정본. 스킬이나 카탈로그 본문에 블록을 쓰거나 고칠 때, load_skill 결과의 links와 warnings를
  해석할 때 사용한다.

  '
tags:
- skill
- common-skill
- skill-link-blocks
- skill-body
source_path: skills/skill-link-blocks
id: pub_87608fe0e26f
category: skill
subcategory: common
updated_at: '2026-12-12T18:31:53.397Z'
---

# skill-link-blocks

스킬 본문의 링크 블록(call, include, pick)을 쓰는 법과 소울스트림 `load_skill`이 그 블록을 푸는 방식의 정본이다. 스킬이나 카탈로그 본문에 블록을 쓰거나 고칠 때, `load_skill` 결과의 `links`와 `warnings`를 읽을 때 쓴다. 발동하는 쪽 규약(언제 `load_skill`을 부르고 `pins`를 어떻게 넘기는지)은 공통 rules `skill-dispatch.md`가 정본이다. 서버 구현은 soulstream `orch-server-ts/src/skills/`(link_blocks.ts, skill_compile.ts, skill_pick_planner.ts)이고 린트 구현은 공통 파일 `skills/skill-creator/scripts/skill_lint.py`다.

## 블록 문법

정보 문자열이 정확히 `link`인 코드 펜스(백틱이나 물결 3개 이상, 들여쓰기 3칸까지) 안에 YAML 매핑 하나를 적는다. 한 블록에는 `call`, `include`, `pick` 가운데 정확히 하나를 둔다. 원문을 그대로 읽어도 뜻이 통하도록 블록 앞뒤 문장을 남긴다.

| 종류 | 받는 키 | 대상 |
|---|---|---|
| `call` | `call`(필수), `when`, `note` | 공통 skills의 스킬 이름 |
| `include` | `include`(필수), `section`(따옴표 필수), `note` | 공통 skills의 스킬 이름이나 공통 catalogs의 카탈로그 이름 |
| `pick` | `pick: catalog`(필수), `axis`(필수, 문자열 목록), `top`(양의 정수, 기본 1), `optional`(참거짓, 기본 false), `note` | `axis`가 겹치는 카탈로그 |

````markdown
```link
call: my-publish-skill
when: 원고가 확정되면
```

```link
include: my-publish-skill
section: "커버와 OG 이미지는 두 키로"
note: 커버 키 규칙만
```

```link
pick: catalog
axis: [subject.identity]
optional: true
note: 정본 인물이 장면에 나올 때만
```
````

- 모르는 키, 다른 종류의 키(include의 `when`, call의 `section` 등), 중복 키, 잘못된 형, 따옴표 없는 `section`, 닫히지 않은 펜스는 린트 E006이다. 서버는 그 블록을 펼치지 않고 원문 그대로 둔 채 경고 `invalid_link_block`을 낸다.
- YAML은 1.1 규칙으로 읽는다. `yes`, `no`, `on`, `off`도 참거짓이 되므로 그런 낱말을 값으로 쓰려면 따옴표로 감싼다.
- 다른 펜스 안의 블록은 풀지 않는다. 설명용 예시는 이 문서처럼 더 긴 펜스로 감싼다.

## 이름 찾기

- 블록 대상은 정식 이름으로 쓴다. 서버는 앞뒤 공백과 대소문자를 무시하고 찾지만 린트는 정확히 같은 이름만 받으므로 대소문자까지 맞춘다. 카탈로그 `aliases`는 블록 대상으로 찾지 않는다(별칭은 린트 E007).
- `load_skill`은 공통 skills와 공통 catalogs만 본다. 에이전트 전용 rules나 skills의 카드, 그 밖의 atom 카드는 바로 include할 수 없다. 그런 정본을 펼치려면 카탈로그 엔트리를 하나 만들어 `body_node_id`가 그 카드를 가리키게 한다. 카드는 옮기지 않으므로 그 카드를 주입받던 프로필은 그대로다(예: 카탈로그 ai-tone-canon이 작가 서소영 rules의 「AI스러운 표현 배제 및 다양화」를 가리킨다).
- 같은 이름(대소문자만 다른 경우 포함)이 스킬과 카탈로그 둘 다에 있거나 카탈로그 둘에 있으면 include가 모호해 실패한다.

## call

펼친 글에는 아래 세 줄만 들어가고 대상 본문은 펼치지 않는다. 읽는 쪽이 그 시점에 `load_skill`로 대상을 다시 부른다.

```text
> 링크: call 대상이름 (when 값)
> 대상 스킬 엔트리의 description
> 그때 load_skill로 부른다
```

- 그래서 대상 스킬의 description이 무엇을 하고 언제 부르는지를 혼자 설명해야 하고, `when`에는 이 자리에서 부르는 조건을 쓴다.
- 대상이 없으면 스킬은 열리고 그 자리에 「링크 오류」 한 줄과 경고 `missing_call`이 붙는다(린트 E007). 카탈로그 이름을 call해도 같다(린트 W107).

## include

- 대상 문서(`section`이 있으면 그 절)를 그 자리에 원문 그대로 펼치고 머리에 `> 링크: include 이름 「절」 (v버전)` 한 줄을 붙인다. `links`에는 출처(`node_id`, `version`, `sha256`, `chars`)가 남는다. 절만 펼쳤는데 나머지가 필요하면 그 `node_id`를 `compile_subtree`로 읽는다.
- `section`은 대상 문서의 머리글 제목과 맞춘다. HTML 주석, 백틱, 앞의 `#`, 닫는 `#` 꼬리와 연속 공백만 무시하고 나머지는 글자 그대로 같아야 한다(「11.」 같은 번호까지). 같은 제목이 둘이면 모호해 실패한다.
- 펼치는 범위는 그 머리글부터, 같거나 높은 단계의 다음 머리글 앞까지다. 머리글 줄과 단계가 그대로 들어오므로 받는 문서의 머리글 단계와 어긋날 수 있다.
- 샤드가 있는 카탈로그를 통째로 include하면 샤드 표가 붙는다. 절만 include하면 붙지 않는다.
- **include가 하나라도 풀리지 않으면(대상 없음, 절 없음이나 모호함, 본문 조회 실패) `load_skill` 전체가 실패한다.** 오류 메시지에 줄과 원인이 나오고, 세션은 `compile_subtree`로 원문을 읽어 블록을 직접 따라야 한다. include되는 절의 제목이나 문서 이름을 바꿀 때는 그 절을 펼치는 스킬을 함께 고치고 린트(E007, E008)를 돌린다.
- 펼친 글 안의 call은 풀리지만, include와 pick은 풀지 않고 원문 그대로 둔 채 경고 `nested_link_unresolved`를 낸다(린트 E010). 그래서 include되는 문서와 절에는 call만 둔다.
- 카탈로그를 include하면 뒤 pick 블록의 자리를 채운 것으로 센다(「위에서 펼침」). bundle 카탈로그면 그 축의 다른 후보는 빠진다.

## pick

pick 블록 하나를 `load_skill(name, intent, pins)`이 아래 순서로 채운다.

1. **후보**: `axis`가 블록 `axis`와 겹치는 카탈로그.
2. **자리 세기**: 자리는 `top`이다. 앞 블록에서 이미 펼친 후보(include 대상 포함)는 이 자리를 채운 것으로 세고 다시 펼치지 않는다(「위에서 펼침」 한 줄). `pins`에 든 후보도 먼저 고른다(자르지 않는다). 남은 자리만 아래로 채운다.
3. **그대로**: 남은 후보 수가 남은 자리 이하이고 `optional`이 아니면 Jev 없이 다 붙인다.
4. **Jev**: 그 밖에는 작업 요청(`intent`)과 스킬 설명으로 후보 카탈로그(`description`, `axis`, `sample_cues`)를 Jev에 한 번 보내 점수를 받는다. 블록마다 높은 순으로 남은 자리만큼 고른다. `optional` 블록은 하한(`min_jev_score` 0.25) 아래를 붙이지 않는다. `intent`가 없으면 Jev를 부르지 않고 `optional` 블록은 비운다.
5. **조합 제어**: `composition: bundle` 카탈로그가 차지한 축의 다른 카탈로그는 뺀다. 고른 bundle 카탈로그의 `bindings` 대상이 함께 골라지면 오버레이 시트 정보를 `active_bindings`로 돌려준다.
6. **샤드**: `shards`가 있는 카탈로그는 루트 본문과 샤드 표를 펼친다. `intent`가 있으면 샤드(이름과 cues)를 Jev에 한 번 더 보내 하한 0.25 이상인 갈래를 점수 높은 순으로 셋까지 표 아래에 본문째 펼치고, 갈래마다 `> 갈래: 이름 (jev 점수)` 한 줄을 머리에 둔다. `intent`가 없으면 표만 둔다. Jev나 갈래 본문 조회가 실패하면 표만 두고 경고 `shard_pick_failed`를 낸다. 펼치지 않은 갈래는 에이전트가 표의 node_id로 읽는다. include로 통째 펼친 카탈로그는 표만 붙는다.

- 고른 카탈로그마다 `> 링크: pick [축] → 이름 (Jev 점수 | pins | only)` 한 줄 뒤에 본문이 펼쳐진다. 샤드 없이 8,000자를 넘는 카탈로그를 고르면 경고 `large_catalog`가 붙는다.
- 필수 블록을 Jev 없이 채울 수 없거나 Jev가 실패하면 고르지 않고 그 자리에 후보 목록과 「작업에 맞는 것을 골라 읽는다」를 두고 경고(`unresolved_pick`, `jev_failed`)를 낸다. 스킬은 열린다.
- 응답의 `pins`를 `intent` 없이 다시 넘기면 같은 선택이 빈 자리까지 그대로 돌아온다. 그래서 한 카탈로그는 한 스킬 안에서 블록 하나(include 대상 포함)에만 둔다(린트 W109).
- 블록이 없는 작업에서 카탈로그를 즉석으로 찾을 때는 `match_skill_catalogs(intent)`를 쓴다(같은 하한).

## call, include, pick 고르기

| 이런 자리면 | 쓴다 |
|---|---|
| 그 단계에서 읽으며 바로 따라야 하는 정본(분류 체계, 금지 표현 체크리스트, 디자인 프리셋) | include. 필요한 절만 펼친다 |
| 나중 단계에서 하는 절차, 따로 다시 돌리는 절차, 다른 세션에 맡기는 절차 | call. 그 단계에 이르러야 불러오므로 처음 받는 글이 작아진다 |
| 요청에 따라 같은 축의 여러 카탈로그 가운데 고르는 자리 | pick. 없어도 되는 축은 `optional: true` |

- include는 펼친 만큼 `load_skill` 결과를 키운다. 부르는 쪽 프로필에 이미 상시 주입된 문서를 통째로 include하면 그대로 겹친다. 그런 정본은 필요한 절만 include한다.
- 다른 스킬 전체를 include하지 말고 call한다. 다른 스킬의 한 절을 그대로 따라야 할 때만 그 절을 include한다.
- 카탈로그는 call하지 않는다(린트 W107). 늘 쓰면 include, 고르면 pick이다.

## load_skill 결과 읽기

- `links`: 블록마다 `kind`, `line`, `candidates`, `selected`(`name`, `reason`은 include, above, pinned, only, jev 가운데 하나, `jev_score`, `source`, `shards`(`name`, `node_id`, `jev_score`)), `excluded`(`name`, `reason`은 top, below_floor, bundle_axis, no_intent 가운데 하나), `when`, `note`.
- `warnings`의 코드: `body_has_children`(본문 노드의 자식 카드는 읽지 않음, 린트 W108), `missing_call`, `invalid_link_block`, `nested_link_unresolved`, `large_catalog`, `no_intent`, `unresolved_pick`, `jev_failed`, `shard_pick_failed`, `pin_unused`, `pin_conflict`.
- `total_chars`는 펼친 뒤의 글자 수다. 린트 W104가 보는 원문 길이와 다르다.
- 컴파일은 170초 안에 끝나야 한다. 넘으면 오류로 끝난다.

