---
title: path-conventions.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules/general/path-conventions.md
id: pub_958d84b2f322
category: rule
subcategory: common
updated_at: '2026-12-17T01:32:34.128Z'
---

# 경로 규칙

## cwd 변경 금지

`cd`로 작업 디렉토리를 변경하지 않는다(Bash 호출 간 cwd가 유지되어 후속 경로가 꼬임). 절대경로나 워크스페이스 루트 기준 경로를 쓰거나 아래로 대체한다.

1. **bash subshell**: `bash -c "cd {target} && {command}"`
2. **gh CLI `-R` 옵션**: `gh pr create -R {owner/repo} -B main -H {branch}`
3. **도구별 디렉토리 옵션**: `git -C`, `pnpm --dir`, `npm --prefix` 등

## 항상 상대 경로 사용

문서와 스킬 지침의 경로 표기는 워크스페이스 루트 기준 상대 경로나 절대 경로를 쓴다. Windows 드라이브 경로나 사용자 홈 절대경로를 직접 쓰지 않는다.

## 넓게 훑지 않는다

위치를 모르는 파일이나 문자열을 `/`, 홈, 워크스페이스 루트 전체에서 `find`나 `grep -r`로 찾지 않는다(Bash 시간 제한 초과 및 WSL의 Windows 드라이브 전체 탐색 위험). 짐작 가는 리포에서 `git -C <리포> ls-files | grep <이름>`이나 `git -C <리포> grep`을 쓰고, 리포 밖은 폴더 하나로 좁혀 `-maxdepth`를 준다. 서비스 코드와 설정 위치는 `cogito` 스킬이 있으면 그것으로 묻는다.

- 서로 결과를 기다릴 필요가 없는 읽기와 검색은 한 응답에 모은다. 단건은 내장 도구로 처리한다.
