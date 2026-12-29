---
title: statechart
description: '상태가 여러 갈래로 동시에 도는 시스템(카드, 세션, 배포 흐름)의 규칙을 계층과 병렬 영역의 스테이트차트로 정리하고, XState
  정의에서 그림을 뽑아 약속 위반과 멈춤 같은 논리적 구멍을 찾는다. 「스테이트차트로 그려줘」, 「상태 규칙 정리」, 상태 조건이 여러 곳에 흩어진
  코드를 고치거나 상태 규칙 PR을 낼 때 사용한다. 그림을 문서에 예쁘게 넣는 일은 diagram-autolayout과 html-diagram을
  이 스킬에서 부른다.

  '
tags:
- skill
- common-skill
- statechart
- skill-body
source_path: skills/statechart
id: pub_f6e64c3d9ae5
category: skill
subcategory: common
updated_at: '2026-12-10T02:45:45.814Z'
---

# statechart

상태가 여러 갈래로 동시에 도는 시스템(소울스트림 카드, 세션, 배포 흐름 등)의 규칙을 스테이트차트로 정리하고 그림으로 보이며 논리적 구멍을 찾는 스킬이다. 정본은 제품 코드의 XState 정의 하나이며 그림은 거기서 추출한다(손 그림은 정의가 아직 없는 분석/설계 초안 단계뿐).

## 언제 쓰나

- 같은 상태 조건이 여러 파일에 복사돼 있거나, 상태 규칙 변경 PR을 내거나 검토할 때, 결함을 「상태를 지나는 경로」로 보여야 할 때.
- **쓰지 않는 곳**: 한 함수 안의 단순 분기, 순서도와 시스템 구성도.
- **TLA+ 미사용**: 트랜잭션 행 잠금 안의 단일 단계 전이는 정의 전수 탐색만으로 충분하며 모형-코드 괴리는 5절 대조 시험으로 메운다.

## 1. 실제 상태를 찾는다

이름 붙은 enum에서 시작하지 않는다.

1. **영역 나누기**: 서로 독립적으로 바뀌고 시스템이 기억하는 값을 영역으로 나눈다(예: 카드 상태, 열린 질문, 깨울 예약, 담당).
2. **계산 값 제외**: 구성에서 계산되는 출력(예: 카드 「판의 장」)은 영역에서 뺀다.
3. **상위 상태 찾기**: 두 곳 이상 복사된 조건(예: `status in (on_hold, done, cancelled)` -> 「내려감」)을 상위 상태로 묶는다. 하위 상태 하나만 보는 자리는 결함 후보다.
4. **이름 없는 상태 명명**: 코드가 다르게 분기하는데 이름이 없는 상태(예: 「한도 막힘, 깨울 예약 걸림」)를 문자열 비교, 타 표 재집계, 상황판 글 변경 자리에서 찾아 이름 붙인다.
5. **권한과 기록 분리**: 주체 권한은 권한 표에, 개별 기록 일생은 기록에 두고 영역에는 「있는가」만 올린다.
6. **구성 수 비교**: 이름 붙은 상태 수, 도달 구성 수, 저장 칸 구분 구성 수가 크게 다르면 스테이트차트가 유효하다.

## 2. 그리는 규칙

- **계층**: 공통 전이와 진입/이탈 효과는 상위 상태에 한 번만 적는다(하위 상태 하나에만 있으면 결함).
- **병렬 영역**: `--`로 나누고 영역 간 맞물림은 조건 `[...]`과 효과 `/ ...`로 드러낸다.
- **말**: 변수/함수/사건 코드명 대신 읽는 사람이 겪는 말(「디렉터가 말한다」, 「한도가 풀려 깨운다」)을 쓰고, 결과가 같은 사건은 한 화살표로 합친다. 타 영역 상태 조건은 그 영역 상태 이름으로 대괄호에 적는다.
- **결함 표시**: 약속 위반 상태는 `breaks`(빨강), 일부 구성 위반은 `mayBreak`(주황), 결함 최단 경로는 `bugPath`. 서로 다른 약속 위반을 합치지 않고, 범례나 본문에 색 이름과 상태 이름, 어긴 약속을 명시한다.
- **크기와 숨기기**: 전체 1장 + 상세 3~5장으로 나누고 한 장 화살표는 20개 안팎. 넘치면 동일 동작 상태 병합 후 반복 되돌림 등을 숨기되, (1) 모든 상태가 시작에서 도달 가능, (2) 출구가 있는 상태는 화살표 1개 이상 유지, (3) 한 화살표 사건은 전부 숨기거나 전부 유지하고 숨긴 목록을 밝힌다.
- **방향**: `direction TB`로 세로 적층(폭이 2000px을 크게 넘지 않게 유지).

## 3. Mermaid로 적고 렌더한다

분석 단계와 생성기 출력은 Mermaid `stateDiagram-v2`다. 상태 ID는 영문, 표시명은 `ID: 이름` 또는 `state "이름" as ID`.

```mermaid
stateDiagram-v2
    direction TB
    classDef breaks fill:#ffecee,stroke:#e72e3b
    state "카드 한 장" as Card {
        state "카드 상태" as Status {
            state "판 위" as On {
                Running: 실행 중
                Asked: 질문으로 막힘
                Running --> Asked: 질문을 올린다
                Asked --> Running: 디렉터가 말한다
            }
            state "내려감" as Off {
                Hold: 보류
                Done: 완료
            }
            On --> Off: 내린다 / 판의 장을 내림
            Off --> On: 다시 연다 / 질문 장 다시 올림 [보류에서만] (어긋남 7)
        }
        --
        state "예약" as Resv {
            NoResv: 예약 없음
            Wake: 한도가 풀리면 깨움
            NoResv --> Wake: 담당이 짧은 한도로 끝난다
            Wake --> NoResv: 한도 막힘을 떠난다
        }
    }
    class Off breaks
    class Wake breaks
```

렌더는 Pele(`pele@1.9.0`, `$HOME/.cache/statechart-pele`, 색은 `assets/statechart.css`)를 쓴다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/statechart/scripts/render.py" <파일.mmd 또는 폴더> [--png] [--dark]
```

- `--png`는 Playwright Chromium을 띄우므로 무거운 작업 규칙(`hub-node`는 `heavy_verify.py` 러너)과 노드별 `-P` 실행 파일(`node-python.md`: hub-node `python3 -P`, Windows `python -P`, Python 3.10 WSL `python3.11 -P`)을 따른다. 렌더 후 PNG를 열어 상자 포함 관계를 눈으로 확인한다.
- **Pele 4대 함정**:
  1. 상위 블록에 하위 상태 대상 화살표를 적으면 하위가 상자 밖으로 빠진다 -> 하위 간 화살표는 선언 블록 안에, 층간 화살표는 상위끼리 잇는다.
  2. `--` 영역은 항상 가로 배치 -> 영역이 셋 이상이면 `--`로 둘만 나누고 둘째 칸 안에 나머지를 상위 상자로 세로 적층한다.
  3. 화살표 색 변경 불가 -> 결함 화살표는 라벨 끝 `(어긋남 N)` + 도착 상태 표시.
  4. Mermaid `theme` 설정 무시 -> CSS 파일에서만 색 변경.

## 4. 코드의 정의에서 그림을 뽑는다 (XState v5)

- **쓰는 것**: `setup`, `createMachine`(계층, `type: "parallel"`, 사건, 이름 붙은 가드/액션), 순수 함수 `transition(machine, snapshot, event)` -> `[다음 스냅숏, 할 일]`, `machine.resolveState({ value })`, `xstate/graph`.
- **쓰지 않는 것**: `createActor` 상주 실행기, 스냅숏 통째 저장, Stately 외부 시각화.
- **DB 연동**: 행 잠금 트랜잭션 안에서 `resolveState` -> `transition` -> 결과 칸 쓰기, 돌려받은 할 일은 커밋 후 실행.
- **표시 이름 정본**: 상태 `description`과 사건/조건/할 일 표시명 표를 정의 옆에 한 번만 두고 그림과 문서가 공유한다(설명 누락 전이는 생성 실패).

### 판정 기계의 모양

- **영역 나누기**: 저장 칸별 병렬 영역 + 순서 있는 거절/무변경/허용을 고르는 `verdict` 영역.
- **할 일은 기호로만**: 서비스가 판정 후 decoder 번역 쓰기만 저장기에 전달. 저장기는 SQL fence와 칸 갱신(번호, version, 감사 칸)만 담당하고 상태 분기를 두지 않는다.
- **입구 표**: 카드 상태 무관 주체 거절은 잠금 전 입구 표 하나에서 처리(기계 가드 중복 금지).
- **단계 증거**: 잠금/비용이 드는 읽기는 단계로 나누어 가드 직전에서 `needsEvidence`를 반환(쓰기/오류 없음)하고 서비스가 해당 단계만 읽어 재판정한다.
- **fence는 값으로**: SQL fence 결과를 증거 값으로 넘기고 기존 오류 문구/코드는 formatter가 유지한다.
- **명령만 사건으로**: 내부 보조 단계는 효과로 두고, 기계의 모든 사건은 런타임 호출지를 가져야 한다.

### 생성기 (소울스트림)

- 생성기: `orch-server-ts/src/statechart/mermaid.ts` (한 그림 최대 화살표 25개, 초과 시 보기 분할; 숨긴 사건은 출처 표 기재).
- 카드 보기 정의: `orch-server-ts/src/cards/state/card_charts.ts` -> 규칙 문서 `docs/cards/card-state.md`, 생성물 `docs/cards/generated`(`.mmd`, `.svg`, `.png`, `promises.json`).
- 재생성: `corepack pnpm@10.32.1 --dir orch-server-ts exec tsx scripts/card-state-charts.ts ../docs/cards/generated` (`.mmd` 변경 시 3절로 `.svg`/`.png` 갱신).
- 정합 테스트: `tests/card-state-charts.test.ts`(정의-생성물 불일치 실패), `tests/card-machine-inventory.test.ts`(호출지 없는 사건 또는 허용 목록 외 cards 쓰기 SQL 실패). 상태 규칙 PR에는 재생성 산출물을 함께 커밋한다.

## 5. 구멍을 검증한다

1. **약속 코드화**: 구성을 받아 참/거짓을 반환하는 불변식 함수로 작성한다(통과용 완화 금지).
2. **전수 탐색**: `getAdjacencyMap`으로 도달 구성 전체를 검사해 위반은 `breaks`/`mayBreak`, `getShortestPaths` 최단 경로는 `bugPath` 표시.
3. **멈춤 탐지**: 모든 도달 구성에 사용자 가시 표시 또는 시각 사건 탈출 경로가 있어야 한다.
4. **대조 시험**: `getShortestPaths`, `getSimplePaths`, `createTestModel`로 뽑은 사건 경로를 실제 서비스/시험 DB에 실행해 결과 칸을 대조한다(실제 미재현 경로는 기계 오류 우선 의심). 기존 코드 구조 전환 시 전환 전 관측 fixture를 고정해 재생/예측 모두 일치시키며(재수집 금지), 구조 전환 PR에 동작 변경을 섞지 않는다.
5. 상태 규칙 변경 PR마다 2~3번을 실행하고 생성 그림을 첨부한다. 트랜잭션 밖 다단계 경로는 마지막 쓰기의 조건 재검증을 별도 확인한다.

## 6. 예쁘게 보이기 (다이어그램 스킬과 조합)

원본(`.mmd`)은 하나만 두고 쓰임에 따라 렌더만 나눈다.

| 쓰임 | 그림 |
|---|---|
| 카드 증거, PR, 검토 | Pele 렌더(라이트/다크 PNG) |
| 발행 문서(`html-make`) 전체/상세/고칠 자리 전후 | `diagram-autolayout` `statechart` 블록 |
| 상태 클릭 상세 탐색 | `html-diagram` 페이지 |

- **발행 문서 삽입**: 3절 `.mmd` 또는 `statechart` 블록을 그대로 `am_svg.py`에 넘긴다.
  ```bash
  python3 "$AGENT_COMMON_FILES_DIR/skills/diagram-autolayout/scripts/am_svg.py" <파일.mmd 또는 초안.md> --out-dir <출력 폴더>
  ```
  Pele와 달리 병렬 영역 자동 세로 적층, 층간 화살표 `! L<줄>` 경고가 동작하지만 원본은 Pele 호환(3절)을 유지한다. `manifest.json` `width`가 문서 칸(Index 920px)을 넘으면 분할하고, `title:`은 본문 소제목/캡션으로 쓴다(노트/포크/조인/선택/히스토리 미지원). 결함 표시 아래에는 색 이름과 상태 이름을 적은 범례 문장을 둔다.
- **고칠 자리 전후 그림**: 결함 조각에 줄 앞 `+ `, `- `, `~ `(상태/상위 상태 전용, 화살표 줄 오류; 라벨/조건 변경은 `-`/`+` 쌍)를 붙여 `diagram-autolayout`으로 뽑는다(Pele 원본에는 미사용).

```link
call: diagram-autolayout
when: 스테이트차트 전체 그림, 상세 그림, 고칠 자리 전후 그림을 html-make 문서에 넣을 때
```

- **탐색 페이지**: 상태 클릭 시 상세 패널에 입출력 사건/조건/할 일, 코드 위치, 어긋남 설명을 보이고 영역을 경로 필터로 둔다.

```link
call: html-diagram
when: 상태를 눌러 상세를 보는 탐색 페이지가 필요할 때
```

## 7. 넘기기

PNG와 `.mmd` 원문, 결함별 한 줄(어긴 약속, 읽는 사람 문장, 경로), 모형 제외/숨긴 화살표, 재생성 명령을 함께 넘긴다(카드는 PNG를 확인 항목 증거로 첨부).

## 출처

읽는 사람의 말, 대괄호 조건, 20개 안팎 크기, 병합/숨기기, `breaks`/`mayBreak`, 코드 대조 원칙은 pstack `statechart` 스킬(MIT, Lauren Tan, `NOTICE.md`)을 XState 기준으로 적용했다.

