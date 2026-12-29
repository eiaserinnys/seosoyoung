---
title: pkg-map
description: '프로젝트·패키지의 소스 위치, 디렉토리 구조, 주요 심볼 개요가 필요할 때 사용한다. 이미 파일 경로와 심볼을 알거나 함수
  호출 관계·데이터 전파만 필요하면 생략한다.

  '
tags:
- skill
- common-skill
- pkg-map
- skill-body
source_path: skills/pkg-map
id: pub_5032af142a66
category: skill
subcategory: common
updated_at: '2026-10-03T18:37:08.658Z'
---

# pkg-map

실제 체크아웃에서 패키지 구조를 파악하고, 자연어 요청에 맞는 소스 후보와 심볼을 찾는다.

## 사용 순서

- 리포, 패키지, 파일 위치를 모르면 사용한다. 파일과 심볼을 이미 알면 생략한다.
- 패키지명은 keyword, 동작 설명은 --query로 찾는다. 이미 아는 root는 명시하여 탐색 범위를 줄인다.
- 후보 파일을 확인한 뒤 함수 호출은 trace-call, 데이터 전파는 code-flow-trace로 잇는다.

## 명령

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" [keyword] [--all] [--json]
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" --root .projects/REPO --json
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" --root .projects/REPO --symbols src/example.ts --json
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" --query "Find the editor WebSocket connection on the client and server" --json
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" --root .projects/REPO --query "Restore saved progress from local storage" --no-jev --json
python3 "$AGENT_COMMON_FILES_DIR/skills/pkg-map/scripts/scan.py" --tests PROJECT --json
```

--root는 리포, 워크트리, 하위 패키지의 실제 디렉터리다. 상대 root는 워크스페이스 기준이다. --symbols는 root 기준 상대 경로, 절대 경로, root 안을 가리키는 기존 워크스페이스 상대 경로를 받는다. 존재하지 않거나 root 밖인 파일은 오류다.

## 범위와 jev

- 일반 탐색은 .projects 최상위의 실제 체크아웃을 대상으로 하고 심볼릭 링크와 이름에 --가 든 워크트리는 제외한다. 워크트리는 --root로 지정한다.
- Git 파일 목록과 manifest로 후보를 좁힌 뒤 소스를 읽는다. Git 무시 대상과 비밀 파일은 제외하고 무시되지 않은 신규 소스는 포함한다.
- --query는 TYPESAFE_API_KEY가 있으면 jev-1.13.0의 typed Noul로 범위와 파일을 평가한다. 명시 경로의 심볼 조회에는 API를 쓰지 않는다.
- 각 단계는 scope 후보 12개, 파일 후보 24개, state 48KB, timeout 2초, 재시도 0회다. 실제 후보 경로만 사용한다.
- IDF는 jev 파일 후보 선정에만 적용한다. --no-jev와 키 없음은 기존 로컬 후보 및 순위를 보존한다. API 실패도 해당 단계의 로컬 후보로 복귀한다.
- scope 성공 후 file API가 실패하면 이미 선택한 scope의 로컬 파일 후보로 복귀한다. 추가 scope를 읽지 않는다.
- 낮은 점수의 성공 응답도 후보를 삭제하지 않는다. no_match는 읽은 제한 범위의 결과이며 전체 저장소에 구현이 없다는 뜻이 아니다.
- 모델 캐시는 질문, 후보 내용, 모델과 질문 형식 버전을 반영한다. 실패 응답은 캐시하지 않는다.

## 결과와 한계

- 기존 packages와 reminders를 유지하고 status, meta, diagnostics 및 질의 결과를 추가한다. --tests JSON은 기존 배열 형식을 유지한다.
- exit 0은 ok 또는 정상 no_match, exit 1은 partial, exit 2는 error다. 분석 실패를 빈 결과로 보고하지 않는다.
- 실제 root, HEAD, dirty, 분석기, TS compiler/version과 선택 범위, truncation, unexamined_scopes를 확인한다.
- 상위 TS 후보는 실제 AST로 확인하지만 모든 후보가 확정 분석된 것은 아니다. symbol_analysis와 근거 행을 구별한다.
- 로컬 범위 선정에는 누락이 남을 수 있다. 결과가 불충분하면 알고 있는 --root로 좁혀 다시 탐색한다. 항상 빠르거나 모든 정답을 찾는다고 가정하지 않는다.
- Swift는 선언과 구조 개요 수준이다. 측정 자료는 공통 파일 skills/pkg-map/evaluation/README.md에 있다.

## 실행 환경과 준비

- Linux는 `python3`, Windows는 실제 `python`을 사용한다. Windows의 `python3`는 Store 스텁일 수 있으므로 사용하지 않는다.
- Python 3.10은 bootstrap이 만든 `$AGENT_COMMON_FILES_DIR/skills/code-explore-runtime/.venv/bin/python`으로 탐색 스크립트를 실행한다.
- TypeScript는 대상과 상위 경로의 일반 설치 및 pnpm 저장소를 찾고, 없으면 공통 파일의 전용 TypeScript 5.9.3을 사용한다.
- 준비 명령은 `python3 "$AGENT_COMMON_FILES_DIR/skills/code-explore-runtime/scripts/runtime.py" bootstrap`이다. 대상 프로젝트 의존성은 설치하지 않는다. 공유 호스트에서는 heavy-work runner로 실행한다.
- `python3 "$AGENT_COMMON_FILES_DIR/skills/code-explore-runtime/scripts/runtime.py" doctor --root TARGET`로 실제 인터프리터, TOML, Node, rg, TypeScript를 확인한다. Windows와 Python 3.10에서는 위 인터프리터 규칙을 적용한다.
- 분석 중 자동 설치하지 않는다. 준비 실패는 원인을 확인하며 정상 미검출로 취급하지 않는다.
