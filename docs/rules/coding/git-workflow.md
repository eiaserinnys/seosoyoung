---
title: git-workflow.md
description: ''
tags:
- agent-rules
- seosoyoung_codex
- codex
source_path: rules/git-workflow.md
id: pub_5d7f67b6ee12
category: rule
subcategory: coding
updated_at: '2026-12-26T21:55:15.592Z'
---

# Git 워크플로우

코드 수정은 **반드시 워크트리에서** 한다. `.projects`는 노드의 모든 에이전트가 공유하므로 base에서 브랜치를 교체하거나 개인 클론을 만들지 않는다. 워크트리 생성, 제거, 브랜치 삭제는 `worktree-manager` 스킬(Soulstream MCP `list_worktrees`, `create_worktree`, `remove_worktree`, `delete_worktree_branch`)로 하며, 거절(변경 파일, 실행 중 세션, 미보존 커밋)을 강제 삭제로 우회하지 않는다. 패키지나 lockfile을 바꿀 작업은 `setup=none`으로 만들고 워크트리 안에 설치한다.

격리를 켠 노드(`SESSION_ISOLATION_MODE=enforce`)에서는 trusted가 아닌 프리셋 세션이 상자 안에서 돌며, 지정된 쓰기 영역(세션 워크트리, 전용 워크트리 폴더, `.local/tmp`, `.local/artifacts`) 밖은 읽기 전용이다. 위임자가 만든 워크트리는 `create_agent_session`의 `worktree_id`로 넘긴다(경로만 적으면 수정과 커밋이 실패한다). 배포, 재시작, Haniel 승인은 상자 안에서 불가하므로 위임자가 수행한다(상세: `worktree-manager` 「격리 세션」).

## 기본 체크아웃을 읽을 때

`.projects/{리포}` 기본 체크아웃은 낡은 상태일 수 있다. 조사 근거로 코드를 읽을 때는 `git fetch` 뒤 `git show origin/<기본 브랜치>:<경로>`나 `git log origin/<기본 브랜치>`처럼 원격 기준으로 읽는다. 노드에서 실제 구동 중인 코드는 기본 체크아웃이 아니라 그 노드의 실행본(하니엘 서비스 실행 경로, 하니엘 자체는 `haniel-releases`의 `current.txt` 경로)을 확인한다.

## 워크트리 내 작업 규칙

- base 리포 파일 수정 금지(`pnpm add` 포함)
- `git -C <worktree> add .` 사용(`git -C <repo> add`의 pathspec은 리포 루트 기준)
- `.github/workflows/*`를 건드리는 브랜치는 HTTPS 푸시가 거부되므로(PAT에 workflow 스코프 없음) SSH 원격 URL로 푸시한다

## 절차

1. `worktree-manager`로 브랜치와 워크트리 생성
2. lockfile과 `node_modules` 동기화: `pnpm install`(pnpm 모노레포) 또는 `npm ci`(npm 단일). 공유 링크 사용 시 원본 오염을 막도록 독립 설치로 전환한다. 전역 `NODE_ENV=production` 환경에서는 `npm ci`가 devDependencies를 조용히 빼므로 테스트용은 `NODE_ENV=development npm ci --include=dev`를 쓴다(누락 증상: `"Preset jest-expo not found"`, `Cannot find name 'expect'`).
3. 구현 후 바뀐 경로를 직접 실행해 확인(`coding-practice.md`, `verification.md`)
4. 코드 리뷰 에이전트 -> 권고 반영 -> 바뀐 경로 재확인
5. 커밋 -> `git diff main...HEAD`로 전체 변경 보고 -> 푸시 -> PR 생성
6. (위임자) 머지 전 `git fetch origin` -> `git log origin/main..HEAD`. GitHub PR이 충돌 없이 머지 가능(`MERGEABLE`)하면 본선이 앞서 나갔더라도 재병합이나 리베이스 없이 검수 봉인 커밋 그대로 스쿼시 머지한다. 실제 충돌(`CONFLICTING`)이 있을 때만 충돌을 해소한 뒤 `seal.py review --refresh` 경량 갱신으로 최소 단위 시험과 타입검사, 빌드만 확인하고 머지한다. 머지 뒤 `remove_worktree` -> 필요 시 `delete_worktree_branch`

## 테스트 자원 한도

공유 노드(`hub-node`, `cloud-node-1`~`3` 등)에서 실행하는 단위 시험과 빌드 명령은 병렬 워커 상한을 기본 적용한다. Jest와 Vitest는 `--maxWorkers=2` 이하로 제한하고, 그 밖의 시험과 빌드 도구도 동시 워커 수를 2 이하로 제한한다. 위임 세션 가동 중 전체 시험 스위트를 동시 실행하지 않으며, 백그라운드에 파이썬이나 빌드 프로세스를 여럿 동시에 띄우지 않는다. `hub-node`의 무거운 명령은 공통 `heavy-work-lock.md`의 runner를 쓴다.

## 적용 조건

코드를 수정하는 모든 작업. 문서만 수정하면 직접 실행 검증과 코드 리뷰를 생략할 수 있으나 `.projects` 하위 리포면 워크트리는 그대로 적용된다. 워크스페이스 루트 리포 커밋은 `workspace-commit` 스킬을 따른다.
