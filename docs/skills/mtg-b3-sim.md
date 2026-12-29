---
title: mtg-b3-sim
description: 'MTG EDH 브라켓 3 4인 테이블 교란 엔진과 경량 보드 시뮬레이터 CLI로 덱을 평가하고 카드 교체 효과를 비교한다.
  브라켓 3 덱 평가, 골드피시 대 4인 테이블 승률과 승리 턴 비교, A/B 교체 효과 측정, Layer 1 교란 엔진을 import하는 전용
  스크립트가 필요할 때 사용한다. 덱 목록 작성과 카드 정보 조회는 이 스킬이 아니다.

  '
tags:
- skill
- common-skill
- mtg-b3-sim
- skill-body
source_path: skills/mtg-b3-sim
id: pub_13da6065ef8e
category: skill
subcategory: common
updated_at: '2026-12-13T18:40:18.194Z'
---

# MTG 브라켓 3 공용 테이블 시뮬레이터

브라켓 3 4인 테이블을 가정한 교란 엔진(Layer 1)과 경량 보드 시뮬레이터 CLI(Layer 2)다. Layer 1은 내 보드 내용을 모르고 Layer 2는 카드 이름을 모른다. Python 3.11 이상 표준 라이브러리만 쓰며 네트워크를 부르지 않는다. 노드별 인터프리터는 공통 규칙 `node-python.md`를 따른다.

## 쓰는 때

- EDH 브라켓 3 덱의 골드피시 대 4인 테이블 승률, 누적 승리율, 승리 턴 비교
- 카드 교체(A/B) 효과 측정
- 설정으로 표현되지 않는 특수 덱을 Layer 1을 import한 전용 스크립트로 다룰 때

설명서 정본은 `$AGENT_COMMON_FILES_DIR/skills/mtg-b3-sim/README.md`다.

## 실행

```bash
B="$AGENT_COMMON_FILES_DIR/skills/mtg-b3-sim/scripts/b3sim.py"
python3 "$B" classify deck.json --cards cards.json [--emit-config deck_config.json]
python3 "$B" run deck.json --cards cards.json --profiles goldfish,b3 --games 2000 --seed 2558
python3 "$B" compare deck.json --patch patch.json --cards cards.json --profiles goldfish,b3,b3_heavy --games 4000
python3 "$B" ab deck.json --deck-b deck_b.json --cards cards.json
python3 "$B" table-demo --games 4000 --seed 2558
```

- 모든 서브커맨드는 JSON을 표준 출력으로 낸다. `--json-out <경로>`로 파일도 쓴다.
- `run`과 `compare`(`ab`)는 `--format json|md|both`와 `--md-out <경로>`를 받는다. `both`는 표준 출력에 JSON을 내고 `--md-out` 파일에 Markdown을 쓴다.
- 프로필은 `goldfish`, `b3_light`, `b3`, `b3_heavy` 넷이다.

## 입력 형식

1. `deck_rows.json`: 배열. 항목은 `board`(`commanders` 또는 `mainboard`), `qty`, `name`, `mana_cost`, `cmc`, `type_line`, `color_identity`, `oracle_text`, `power`, `toughness`, `loyalty`를 담는다.
2. Moxfield v3 `raw/deck.json`: `boards.commanders.cards`와 `boards.mainboard.cards`만 읽는다. 후보 보드와 사이드보드는 제외한다.
3. 간이 JSON: `{"commander": ["..."], "mainboard": [{"name": "...", "qty": 1}]}`. `--cards scryfall_deck.json`으로 메타데이터를 보완한다.

- 커맨더와 메인보드를 합쳐 100장을 강제한다. 다른 크기를 재현해야 하면 `--allow-size 101`처럼 명시한다.
- A/B 패치는 `--patch`(`{"out": [...], "in": [...]}`), `--deck-b`, 또는 `--out`과 `--in` 인자로 준다. 보유량, out과 in의 수, 패치 후 크기를 검증하고 설정에 반영되지 않은 교체 카드는 `low_fidelity_warnings`로 알린다.

## deck_config.json 4블록

`cards`, `triggers`, `combos`, `wincons` 네 블록이다. 명시한 필드만 자동 분류를 덮어쓴다.

```json
{
  "cards": {"카드 이름": {"roles": ["engine"], "cmc": 4, "mana_cost": "{1}{W}{U}{B}",
            "produces": {"W": 0}, "power": "2", "loyalty": null, "protection": [],
            "threat_weight": 1.5, "priority": 1}},
  "triggers": [{"source": "카드 이름", "when": "landfall", "filter": "",
                "effects": [{"kind": "draw", "value": 1}]}],
  "combos": [{"name": "example", "pieces": ["A", "B"], "zones": "battlefield", "mana": 0, "result": "win"}],
  "wincons": {"combat_lethal": 75, "ultimate_loyalty": 7, "walker_win_default": true,
              "overrun_min_creatures": 5, "engine_online": {"engines": 1}}
}
```

- `roles`: `land`, `ramp`, `draw`, `tutor`, `removal`, `wipe`, `counter`, `protect`, `engine`, `token`, `pw`, `finisher`, `body`. `protection`: `hexproof`, `indestructible`, `phase_blink`, `counter`.
- `priority`는 낮을수록 먼저 시전한다. `produces`는 마나 원천이 지급하는 색을 정한다.
- 격발 `when`: `cast`, `landfall`, `end_step`, `upkeep`, `attack`, `etb`, `token_created`, `draw`. 효과 `kind`: `token`, `draw`, `ramp`, `proliferate`, `counters`, `pump`, `drain`, `loyalty`, `gain_life`. `draw`와 `token_created` 연쇄는 턴당 20회에서 멈추고 경고한다.
- 플레인즈워커 `cards.<이름>`: `win`(bool, 기본 `true`)은 승리 수단 집계 여부, `ult`(int, 미지정 시 `wincons.ultimate_loyalty`)는 궁극기 도달에 필요한 충성, `plus`(int, 기본 `1`, `0` 허용)는 매 턴 충성 증가량이다.
- `wincons.walker_win_default`(bool, 기본 `true`)는 `win`을 적지 않은 워커의 기본값이다. `win`이 꺼졌거나 `ult`가 0 이하인 워커는 충성이 높아도 승리 판정에 들지 않는다. 비승리 워커가 승률에 잡히지 않게 하려면 `false`로 두고 승리 워커에만 `win: true`를 준다.
- `cards.<이름>.dig`(int N)는 `draw` 역할 카드의 한 장 드로를 서고 위 N장에서 한 장 고르기로 바꾼다(대지가 모자라면 대지, 아니면 낼 수 있는 카드 우선). `dig_rest`는 남은 카드를 `top`(서고 위) 또는 `bottom`(기본, 서고 밑)에 둔다. `dig`가 있는 카드는 턴당 세 번 시전 제한에 들지 않는다. `dig`를 지정한 카드는 문구에 "draw a card"가 없어도 `draw` 역할이 자동으로 붙어 시전 시 `dig`가 실행된다.
- `cards.<이름>.draw_n`(int, `0` 허용, 미지정 시 1)은 `draw` 역할 카드를 시전할 때 뽑는 장 수다.
- `cards.<이름>.per_turn`(int)은 그 카드가 전장에 살아 있는 동안 다음 내 턴부터 매 턴 시작에 추가로 뽑는 장 수이고, `per_turn_limit`(int, 선택)은 `per_turn`을 적용할 최대 턴 수다. 전장에서 사라진 카드는 누적 턴 수가 초기화되며, 플레인즈워커는 워커 보드에 살아 있을 때만 `per_turn` 드로를 받는다.
- `cards.<이름>.top_lands`는 그 지속물이 전장에 있을 때 서고 맨 위 대지를 남은 대지 플레이로 놓게 한다. `true`면 늘, 정수 N이면 대지가 N장 이상일 때 켜진다.
- 턴 중에 뽑은 대지와 주문도 남은 대지 플레이와 마나가 있으면 그 턴에 쓴다. `extra_lands`로 생긴 추가 대지 플레이도 그 턴에 적용한다.
- 상대 단발 제거 대상은 전장 진입 순서가 아니라 영구물 위협도 순(콤보 조각, 커맨더, 피니셔, 워커, 엔진, 지속 드로, 추가 대지, 큰 생물, `threat_weight` 반영)으로 정렬한다. 보호 및 카운터 마나 유보는 3턴 이상이면서 전장에 지킬 핵심 영구물(커맨더, 엔진, 워커, 피니셔, `per_turn` 지속물, 콤보 조각)이 있을 때만 동작하고, 1턴에는 순수 카운터 주문을 허공에 시전하지 않는다.
- `classify --emit-config`로 뼈대를 만든 뒤 필요한 카드만 고친다.

## Layer 1 import

```python
import os, sys
sys.path.insert(0, os.path.join(os.environ["AGENT_COMMON_FILES_DIR"], "skills/mtg-b3-sim/scripts"))
from b3sim.table import Table, commander_cost, by_turn, compare_table

t = Table("b3", seed=7, seat="random")
for turn in range(2, 13):
    events = t.step_before_my_turn(turn, lambda: {"threat": 1.0, "permanents": []})
    for event in events or []:
        t.resolve(event.event_id, False)   # 막았으면 True
result = t.outcome(my_win_turn=9)
```

- `step_before_my_turn`이 사건을 하나씩 내고 `resolve(event_id, blocked)`가 결과를 반영한다. 같은 사건을 두 번 해결하면 예외다.
- 막지 못한 사건에만 전멸기의 보드 후퇴, 시계 지연이 적용된다. 시계 지연은 합쳐 +3에서 멈춘다.
- 편의 API `before_my_turn`, `try_counter`, `try_response`, `respond`, `blockers`, `outcome`(`max_turn` 지원)도 유지한다.

## 해석 한계

- 상대는 실제 덱이 아니라 99장 밀도로 굴린 평균 테이블이다. 상대끼리의 교전, 정치, 커맨더 피해, 스택과 우선권, 카드별 개별 규칙은 담지 않는다.
- 절대 승률은 보정되지 않았다. 같은 조건의 덱 사이 비교와 A/B 차이(델타)와 95퍼센트 신뢰구간 중심으로 읽는다.
- A/B 판정은 구간이 0을 벗어나고 실용 문턱(승률 1.0퍼센트포인트, 제한 평균 턴 0.15)을 넘을 때만 `개선` 또는 `악화`이고 그 밖은 `판정 불가`다.
- 카드별 수치는 인과 효과가 아니라 연관 지표다.

