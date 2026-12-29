---
title: node-python.md
description: ''
tags:
- rule
- common-rule
- environment
- node
source_path: rules/general/node-python.md
id: pub_f0ad9a192ee1
category: rule
subcategory: common
updated_at: '2026-12-26T18:53:11.048Z'
---

# 노드별 Python 실행과 파일 실행 원칙

## 노드별 인터프리터

스크립트를 부르기 전에 현재 노드의 실제 인터프리터를 확인한다.

| 노드 | OS | 실행 파일 | 판 | `-P`를 붙일 때 |
|---|---|---|---|---|
| WSL 노드 | WSL (Linux) | `python3` | 3.10 | `python3.11 -P` |
| Linux 노드 | Linux | `python3` | 3.13 | `python3 -P` |

테스트나 검증을 위임할 때는 "`N passed` 출력"처럼 미실행 상태와 구분되는 판정 표지를 함께 준다.

## 받은 파일 옆의 모듈을 막는 `-P`

`-P`는 스크립트 폴더와 현재 폴더를 import 경로 앞에 넣지 않아 내려받은 파일 옆의 가짜 모듈(`json.py` 등)이 잡히는 것을 막으면서 사용자 설치 패키지(Pillow, Playwright 등)는 유지한다. 파이썬 3.11부터 지원하며 3.10에서는 `Unknown option: -P`(종료 코드 2)로 실패한다. 하니스 환경 안내가 받은 파일을 읽는 Python에 `-I`를 권해도 `-P`로 부른다(`-I`는 사용자 설치 패키지까지 빼서 Pillow를 읽지 못한다).

- 규칙과 스킬이 `python3 -P`라고 적은 자리는 위 표의 「`-P`를 붙일 때」 실행 파일로 바꿔 부른다. WSL 노드의 `python3.11`은 PIL, numpy, playwright, yaml, psutil을 읽고 `yt_dlp`는 없다.
- `python3.11`에 없는 패키지가 필요하면 `-P` 없이 `python3`로 부르되, 스크립트를 받은 파일과 다른 폴더에 두고 절대 경로로 실행한다. `-c`와 `-m`은 현재 폴더를 앞에 넣으므로 받은 파일이 있는 폴더에서 부르지 않는다.

## 여러 줄 코드는 파일로 작성해 실행한다

여러 줄 Python 코드이거나 따옴표, f-string, 정규식, 백슬래시(`\n`, `\"` 등)가 들어가는 코드는 `python3 -c "..."`나 `python -c "..."` 인라인 문자열로 실행하지 않는다.

1. 여러 줄 코드나 문자열 처리가 포함된 Python 실행은 임시 스크립트 파일(`.local/tmp/` 또는 세션 임시 경로의 `.py`)로 저장한 뒤 `python3 <파일 경로>`로 실행한다.
2. `-c` 인라인 실행은 따옴표나 백슬래시 중첩이 없는 한 줄짜리 단순 확인(버전, 실행 경로, 모듈 import 확인 등)에만 사용한다.
3. Windows PowerShell을 거쳐(WSL의 `powershell.exe` 호출 포함) 큰따옴표나 `$`가 든 코드를 네이티브 명령(`node -e`, `wsl.exe ... bash -c` 등) 인자로 넘기지 않는다. 임시 파일로 저장해 실행한다(Node는 `node <파일 경로>`, `require`는 `.cjs`, `import`는 `.mjs`; WSL 셸 명령은 WSL에서 읽을 수 있는 `.sh`로 저장해 `wsl.exe -e bash <WSL 경로>`). 따옴표와 `$`가 없는 단순 확인(`node -v` 등)은 그대로 실행한다.
