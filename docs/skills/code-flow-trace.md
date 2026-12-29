---
title: code-flow-trace
description: '필드·payload·URL이 어디서 정의되고 읽히며 변환·노출되는지 데이터 전파를 추적하고 JSON 그래프·마크다운 보고서·HTML
  시각화를 만들 때 사용한다. 단순 함수 정의·호출자·피호출자 조회에는 trace-call을 사용한다.

  '
tags:
- skill
- common-skill
- code-flow-trace
- skill-body
- SKILL.md
source_path: skills/code-flow-trace
id: pub_6b516dde7048
category: skill
subcategory: common
updated_at: '2026-12-17T02:12:07.977Z'
---

# code-flow-trace

필드, payload, URL이 정의, 읽기, 변환, 저장, 노출 지점을 거치는 경로를 정적 분석한다.

## 사용 순서

위치를 모르면 pkg-map으로 범위를 좁힌다. 함수 하나의 정의와 호출 관계만 필요하면 trace-call을 사용한다. 여러 파일에 걸친 데이터 전파와 그래프가 필요할 때 이 스킬을 사용한다.

## 실행

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/code-flow-trace/scripts/run_flow.py" --root .projects/REPO --src src --seed FIELD_OR_URL --lang py --out-dir .local/artifacts/flow
```

한 명령이 추적, 보고서, 시각화를 차례로 실행해 `--out-dir`에 `result.json`, `report.md`, `flow.html`을 만든다. `--lang`은 `py`(trace_flow.py) 또는 `ts`(ts_trace_flow.js)다. 추적이 `partial`이면 보고서와 시각화를 만든 뒤 경고를 출력하고 종료 코드 2를 돌려준다. 추적이 실패하면 보고서와 시각화 없이 끝난다.

추적만 따로 돌릴 때는 개별 스크립트를 쓴다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/code-flow-trace/scripts/trace_flow.py" --root .projects/REPO --src src --seed FIELD_OR_URL --output .local/artifacts/flow/result.json
node "$AGENT_COMMON_FILES_DIR/skills/code-flow-trace/scripts/ts_trace_flow.js" --root .projects/REPO --src src --seed FIELD_OR_URL --output .local/artifacts/flow/result.json
```

--root는 실제 리포, 워크트리, 하위 패키지 경로다. --project는 개별 추적 스크립트에서만 받는 호환 별칭이다. --src는 root 기준 상대 경로나 절대 경로를 받는다. Python의 선택 옵션은 --related-types, --util-funcs, --registry-funcs, --quiet이다. run_flow.py도 같은 옵션을 받고, ts에서는 --quiet만 넘긴다.

## 결과 확인

- Python은 ast, TypeScript는 공용 Compiler API 로더를 사용한다.
- status=ok는 exit 0, partial 또는 error는 exit 2다. 빈 소스와 정상 미검출은 성공이므로 범위 정보도 함께 확인한다.
- JSON의 실제 root와 분석 범위, diagnostics, 파일과 행 근거를 확인한다. 동명 필드 연결은 런타임 전파가 확인됐다는 뜻이 아니다.
- 템플릿 URL, 대괄호 속성 접근, Python dict.get도 분석하지만 동적 생성 값과 런타임 경로는 별도 확인한다.
- Python의 files_analyzed는 부분 실패에서도 수집 파일 수를 나타낼 수 있으므로 성공 파일 수로 해석하지 않는다.

## 보고서와 시각화

`run_flow.py`가 `--out-dir`에 보고서와 시각화를 이미 만든다. 여러 `result.json`을 합치거나 한 단계만 다시 돌릴 때는 개별 스크립트를 쓴다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/code-flow-trace/scripts/flow_report.py" --input result.json --output report.md
python3 "$AGENT_COMMON_FILES_DIR/skills/code-flow-trace/scripts/flow_visualize.py" --input result.json --output flow.html
```

--input 뒤에 여러 JSON을 주면 그래프를 합친다. 시작점, 말단 노출과 끊긴 전달 구간을 근거 파일에서 확인한다. 아티팩트 생성 시 해당 스킬을 따른다.

## 실행 환경과 준비

인터프리터 규칙과 `code-explore-runtime` 준비, 점검(`bootstrap`, `doctor`)은 `pkg-map` 「실행 환경과 준비」를 따른다.


