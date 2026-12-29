---
title: worktree-manager
description: 'Soulstream MCP로 Linux, WSL, Windows의 공유 .projects 워크트리를 생성, 조회, 제거하고
  로컬 브랜치를 정리한다. 리포 수정 전과 워크트리 생성/정리 요청 시 사용한다.

  '
tags:
- skill
- git
- worktree
- skill-body
source_path: skills/worktree-manager
id: pub_bc8526e59909
category: skill
subcategory: common
updated_at: '2026-12-25T18:49:53.682Z'
---

# 공유 워크트리 관리자

공유 `.projects`의 워크트리는 Soulstream MCP(`list_worktrees`, `create_worktree`, `remove_worktree`, `delete_worktree_branch`)로 관리한다(Linux, WSL, Windows 공통). base 리포 브랜치를 바꾸거나 기존 Python `worktree.py`로 우회하지 않는다.

## 대상 확인

워크트리 도구는 호출 세션이 도는 노드에서만 실행된다(노드 지정 인자 없음; 타 노드 워크트리는 그 노드 세션이 생성/제거). projects root 바로 아래 base 이름인 `repo_id`와 현재 세션 `caller_session_id`를 사용한다.

`list_worktrees`로 기존 브랜치, 경로, 관리 상태를 확인한다(20건 페이징이므로 `repo_id`로 좁히고 `nextCursor`로 끝까지 조회). fetch하지 않으므로 원격 보존 여부를 추측하지 않는다.

## 생성

`create_worktree`에 `repo_id`, `branch`, `caller_session_id`를 전달한다.

- 새 브랜치: `mode="new"`(기준 커밋 고정 시 `start_point` 지정).
- 기존 브랜치: `mode="existing"`.
- 기존 unmanaged 워크트리 인계: 경로, HEAD, 소유와 점유 확인 후 `mode="adopt"`, `adopt_path`, `expected_head` 지정(타 세션 소유 인계 금지).

신규 pnpm 저장소는 `setup` 생략 시 `shared_dependencies`와 필수 준비가 기본이다(미지원 노드는 `setup="shared_dependencies", require_setup=true` 명시 및 package-local 실행 파일 직접 확인). 다른 저장소와 `adopt`의 기본값은 `none`이며, 기존 관리 항목 재사용 시 생략한 설정은 저장 계약을 상속한다. 응답의 `setupMode`, `setupRequired`, `setupStatus`, `warnings`를 확인한다.

shared 준비는 원본 의존성 디렉터리를 연결하고 대상 manifest가 선언한 package-local Vitest/Jest 실행 파일의 존재와 실행 가능 여부를 검사한다(root 실행기 부재는 정상, workspace import와 버전 호환은 별도 검증).

오래된 base, 패키지나 lockfile 변경 작업은 처음부터 `setup="none"`으로 만들고 반환 경로 안에 독립 설치한다(`soulstream`은 `corepack pnpm@10.32.1 install --frozen-lockfile`). 공유 `node_modules`로 add/install하지 않는다(base 오염).

설치 전 작업 폴더 루트와 패키지별 `node_modules`가 링크인지 모두 확인하고, 하나라도 링크면 설치하지 말고 변경 보존 후 `mode="existing", setup="none"`으로 다시 만든다.
- Linux/WSL: `find <작업 폴더> -name node_modules -prune -exec ls -ld {} \;` (`->` 확인)
- Windows PowerShell: `Get-Item <node_modules 경로> | Select-Object FullName, LinkType, Target`

`soul-app`은 pnpm workspace 밖 독립 npm 프로젝트이므로 `setup="none"`으로 만들고 반환 경로에서 `NODE_ENV=development npm --prefix soul-app ci --include=dev`를 실행한다(shared 준비로 대체 금지).

```json
{
  "repo_id": "soulstream",
  "branch": "feature/example",
  "mode": "new",
  "setup": "shared_dependencies",
  "caller_session_id": "<현재 세션 ID>"
}
```

반환된 `worktreeId`와 `path`가 정본이며 브랜치 문자열로 경로를 추측하지 않는다(`reused=true`는 기존 항목 재사용).

기존 dependency 링크가 있는 워크트리 `adopt`는 `setup="none"`으로 인계한다(`shared_dependencies` pathspec 오류 시 원본 링크 재작성 금지, 인계 결과와 경고 확인).

`shared_dependencies` 워크트리에서 공유 base 미동기화로 선언 패키지가 누락된 경우, 막히는 검증을 반복하거나 점유 중인 자기 워크트리에 `remove_worktree`를 부르지 않는다. 가능한 검증만 마쳐 커밋/푸시/PR을 준비하고 누락 패키지와 미검증 범위를 위임자에게 보고한다.

## 세션 연결

같은 노드 위임(`create_agent_session`) 시 `worktree_id`를 전달하고 워크트리 소유 폴더를 상속한다(다른 폴더 세션 연결 시 `WORKTREE_FOLDER_MISMATCH`). 원격 `create_remote_agent_session`에는 `worktree_id`가 없으므로 해당 노드 세션이 직접 만든다. 초기 실행과 resume의 실제 cwd와 workspace가 반환 경로인지 확인하며, 경로 유실 시 base 리포로 대체 실행하지 않는다.

## 격리 세션 (enforce 노드)

`SESSION_ISOLATION_MODE=enforce`인 Linux 노드에서는 trusted가 아닌 프리셋 세션(DeepSeek, Terra, Luna 등)과 격리 세션의 하위 세션이 상자 안에서 돈다. 쓰기 가능 경로는 다음뿐이고 나머지는 읽기 전용이다.

- 세션 전용 워크트리 폴더 `.projects/.isolated/<세션 ID>/`
- 연결 워크트리(`create_agent_session`의 `worktree_id`)
- 세션 디렉터리
- 워크스페이스 `.local/tmp`, `.local/artifacts`
- 격리 캐시

규칙:
- 위임자가 워크트리를 만들어 격리 세션에 넘길 때는 `create_worktree(setup="none")`로 만들고 `create_agent_session`에 `worktree_id`와 `folder_id`(소유 폴더)를 함께 넘긴다. 의존성은 격리 세션이 반환 경로 안에 독립 설치한다(`shared_dependencies`는 「node_modules가 symlink입니다」로 거부, `folder_id` 생략 시 `WORKTREE_FOLDER_MISMATCH`, 경로만 프롬프트로 주면 읽기 전용).
- 격리 세션이 직접 `create_worktree`를 부르면 `.projects/.isolated/<세션 ID>/` 아래 `setup="none"`으로 생성된다(`adopt`, 타 세션 재사용, 공유 setup 거절).
- enforce 전 만든 워크트리의 격리 대상 세션을 재개하면 읽기 전용이 되므로 `worktree_id`를 넘긴 새 세션에 이어 맡긴다.
- 종료되거나 오류로 멈춘 격리 세션 워크트리를 `git worktree remove`로 치우지 않는다(소울스트림 등록이 `ready`로 남아 같은 브랜치 `mode="existing"` 시 `uq_worktrees_live_branch` 거절). 새 세션에 넘길 때는 새 브랜치 이름(`<원래>-fix`, 기준은 원래 head)으로 `mode="new"`를 만들어 푸시/PR한다(끝난 격리 세션 재개 대신 사용).
- 격리 노드 호스트 git 전역 설정 `gc.packRefs false`를 되돌리지 않으며 새 격리 노드에도 설정한다(호스트 gc가 브랜치를 `packed-refs`로 묶으면 상자 안에서 「No commits yet」 발생).
- 정본 경로 지도: soulstream `docs/pathmaps/session-isolation.md`.

## 작업 종료

1. 필요한 커밋, 원격 보존, 머지 결과를 확인한다.
2. 해당 워크트리의 실행 세션 종료를 확인한다.
3. `remove_worktree(worktree_id, caller_session_id)`를 호출한다.
4. `list_worktrees(worktree_id)`로 `dbState="removed"`와 경로 제거를 확인한다(인자 없는 조회는 제거 항목 제외; 다건 조회는 `include_removed=true`).
5. 로컬 브랜치 정리 시 `delete_worktree_branch`를 별도 호출한다.

`remove_worktree`는 브랜치와 repo 공용 stash, dependency 링크 원본을 보존하며 `node_modules`, venv, 빌드 결과, 캐시 같은 ignored 파일은 워크트리와 함께 지운다. 남길 산출물은 커밋하거나 워크트리 밖으로 옮긴다(`node_modules` 복사 보존 금지). 기존 도구 링크/파일로 제거가 거절되면 작업물만 옮긴 뒤 재호출한다(링크 원본 삭제 금지, 워크트리 수동 삭제 금지).

## 자동 정리

각 노드 `soul-server`는 기동 10분 뒤부터 60분마다 아래 조건을 모두 만족하는 관리 워크트리를 제거한다(브랜치 유지, DB 비관리 워크트리 제외).

- 실행 중 세션 없음.
- 마지막 활동(연결 세션 갱신, gitdir `HEAD`/`index`/`logs/HEAD` 변경) 후 3시간 경과.
- 커밋하지 않은 tracked/untracked 변경 없음(hub-node는 전역 ignore `$HOME/.config/git/ignore`의 `.local/`, `node_modules`, `test-results/`를 ignored로 보고 함께 삭제하므로 워크트리 안 `.local`에 자료를 두지 않고 커밋하거나 워크트리 밖 `.local/artifacts`로 옮긴다).
- HEAD가 origin 브랜치에 푸시돼 있거나 머지된 PR head SHA와 일치(연결 카드가 모두 완료나 취소면 미푸시 커밋이 있어도 제거, 로컬 브랜치 ref는 유지).
- 다음 중 하나: 생성 후 커밋이 기본 브랜치에 머지됨 / HEAD가 머지된 PR head SHA와 일치(`gh pr list` 확인) / 연결 카드 모두 완료나 취소 / 7일간 미활동.

hub-node에서는 크론이 10분마다 쉬는 cargo `target`을 정리한다(평소 3시간 미빌드/비점유, 디스크 여유 100G 미만 30분, 50G 미만 비빌드 즉시).

자동 정리된 워크트리 세션 재개 시 `WORKTREE_UNAVAILABLE`가 나므로, 같은 브랜치로 `mode="existing"` 워크트리를 새로 만들어 새 세션에 붙인다.

## 거절과 재시도

- `WORKTREE_SETUP_REQUIRED`: 변경 보존 후 점유 세션 종료 -> `remove_worktree` -> 같은 브랜치 `mode="existing", setup="none"` 재생성 후 독립 설치.
- `WORKTREE_SETUP_CONTRACT_MISMATCH`: 저장된 준비 계약 변경 시도. 위 복구 순서를 따른다.
- `WORKTREE_IN_USE`: 사용 세션 종료 후 재확인.
- `WORKTREE_DIRTY`: tracked/untracked 파일 커밋 또는 보존 후 재호출(ignored 파일은 사유 아님).
- `UNPRESERVED_COMMITS`: 원격 보존 또는 머지 확인(강제 삭제 우회 금지).
- `WORKTREE_MCP_DISABLED`: 그 노드는 워크트리 도구가 꺼져 있다. `git -C .projects/<리포> worktree add`로 `.projects/{리포}--{브랜치-슬러그}`를 직접 만들고, 자동 정리 대상이 아니므로 끝나면 `git worktree remove`로 직접 치운다.
- 그 밖의 미지원/비활성 capability: 노드 상태와 오류 보고(구 스크립트 우회 금지).

Windows 생성/제거는 운영 설정에 따라 최대 30분 걸릴 수 있으므로 대기 초과로 중복 호출하지 말고 실제 결과와 목록을 확인한다. marker 없는 `initializing` 항목을 임의 unlock/force/prune하지 않는다. Windows remove가 파일 handle 잔류로 실패하면 프로세스 종료 및 handle 해제 확인 후 같은 `worktree_id`로 재호출한다(이미 제거된 ID는 `reused=true` 종결, 타 프로세스 일괄 종료 금지). 시간 제한 env는 작업 중 임의 변경/재시작하지 않는다.

## 범위

Haniel 내부 배포 staging은 이 스킬의 정리 대상이 아니다. Python venv는 실제 인터프리터를 확인해 반환된 워크트리 안에 만들며 운영 venv를 재사용하지 않는다.
