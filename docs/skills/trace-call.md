---
title: trace-call
description: '함수·메서드의 정의 위치, 호출자, 피호출자를 AST로 추적할 때 사용한다. 소스 위치·구조 개요는 pkg-map, 필드·payload·URL의
  데이터 전파는 code-flow-trace를 사용한다.

  '
tags:
- skill
- common-skill
- trace-call
- skill-body
source_path: skills/trace-call
id: pub_dc646d1c7ad1
category: skill
subcategory: common
updated_at: '2026-10-26T01:26:39.593Z'
---

# trace-call

Python과 TypeScript 함수의 정의, 호출자, 피호출자를 추적한다.

## 사용 순서

- 위치를 모르면 먼저 pkg-map으로 후보를 좁힌다. 이미 위치와 심볼을 알면 바로 실행한다.
- 함수 호출이 아닌 필드, payload, URL 전파는 code-flow-trace를 사용한다.
- 대상 리포, 워크트리, 하위 패키지를 알면 --root로 실제 디렉터리를 명시한다. 상대 경로는 워크스페이스 기준이다. 기존 --project 이름도 지원한다.

## 명령

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/trace-call/scripts/trace.py" SYMBOL --root .projects/REPO --resolve --json
python3 "$AGENT_COMMON_FILES_DIR/skills/trace-call/scripts/trace.py" SYMBOL SECOND_SYMBOL --root .projects/REPO
python3 "$AGENT_COMMON_FILES_DIR/skills/trace-call/scripts/trace.py" SYMBOL --root .projects/REPO --direction callers
python3 "$AGENT_COMMON_FILES_DIR/skills/trace-call/scripts/trace.py" SYMBOL --root .projects/REPO --direction callees
python3 "$AGENT_COMMON_FILES_DIR/skills/trace-call/scripts/trace.py" SYMBOL --root .projects/REPO --count --json
```

--resolve는 import, 별칭, 재수출 근거로 관계를 확인한다. confirmed와 unresolved를 구별하고 evidence의 파일과 행을 확인한다. 동명 후보를 확정 호출로 보고하지 않는다. 동적 호출과 실제 객체 타입 추론은 별도 확인한다.

## 결과와 캐시

- status=ok는 exit 0, partial 또는 error는 exit 2다. 정상 미검출과 실패를 구분한다. 부분 실패에서도 남은 후보와 diagnostics를 보존한다.
- metadata와 scopes에서 실제 root, HEAD, dirty, 분석기와 TS 버전, 수집 범위, 캐시 적중을 확인한다.
- 소스 변경은 파일별로 반영하고 분석기, 로더, TS와 설정 변경은 캐시를 무효화한다. --no-cache는 강제 재분석할 때만 사용한다.
- 같은 범위의 실행이 항상 빨라진 것은 아니다. 위치를 알면 범위를 좁히며 속도 주장은 같은 범위의 실측에 근거한다.

## 실행 환경과 준비

인터프리터 규칙과 `code-explore-runtime` 준비, 점검(`bootstrap`, `doctor`)은 `pkg-map` 「실행 환경과 준비」를 따른다.


