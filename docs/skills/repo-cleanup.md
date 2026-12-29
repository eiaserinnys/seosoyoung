---
title: repo-cleanup
description: '.projects/ 하위 GitHub 리포지토리들을 체계적으로 정리합니다.

  머지된 로컬/원격 브랜치 삭제, 깨진 워크트리 등록 제거, 끓어진 로컬 폴더 정리,

  그리고 깨진 테스트 식별 및 수정을 수행합니다.


  "리포 정리", "브랜치 정리", "워크트리 정리", "머지된 브랜치 삭제", "브랜치 청소",

  "깨진 워크트리", "끓어진 폴더 정리", "orphaned worktree", "repo cleanup",

  "branch cleanup", "worktree cleanup", "stale branches", "오래된 브랜치 삭제",

  "리포 청소" 같은 요청 시 사용하세요.


  특정 리포 하나만 대상으로 하거나 전체 .projects/ 리포를 대상으로 할 수 있습니다.

  '
tags: []
source_path: skills/repo-cleanup
id: pub_dcfbedb67760
category: skill
subcategory: common
updated_at: '2026-12-17T02:12:00.021Z'
---

# 리포 정리 스킬

`.projects/` 하위 리포지토리에 쌓인 머지된 브랜치, 깨진 워크트리, 끊어진 로컬 폴더를 정리하고, 요청 시 깨진 테스트를 수정한다.

## 정리 항목

| 항목 | 설명 |
|---|---|
| 머지된 브랜치 | `main`에 머지된 로컬 및 원격 브랜치 |
| 깨진 워크트리 등록 | git에 등록됐지만 디렉토리가 없는 워크트리 |
| 끊어진 로컬 폴더 | `{repo}--*` 폴더가 존재하지만 git 워크트리로 미등록 |
| 미푸시 커밋 | 워크트리에 원격 미반영 커밋이 있으면 내용 보고 후 푸시 확인 |
| 깨진 테스트 | 요청 시 `main` 브랜치에서 실패하는 테스트 실행 및 수정 |

## 절차

### 1단계: 대상 리포 결정

특정 리포 언급 시 해당 리포만, 없으면 `.projects/` 하위 모든 기본 리포(`--` 없는 것)를 처리한다.

```bash
ls .projects/ | grep -v "\-\-"
```

### 2단계: 각 리포 상태 조사

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/repo-cleanup/scripts/survey.py" --root .projects
```

`--repo {repo}`로 대상을 좁히고(여러 번 쓸 수 있다), 생략하면 `--` 없는 git 리포를 모두 조사한다. 리포마다 `git fetch --prune`을 먼저 실행하므로(원격 추적 ref가 정리된다) 네트워크를 쓰지 않으려면 `--no-fetch`를 붙인다. 브랜치와 폴더는 지우거나 옮기지 않고, 리포별로 `merged_local`, `merged_remote`, `broken_registrations`, `orphan_dirs`, `unpushed`를 JSON으로 출력한다. 기준 브랜치는 `origin/HEAD`(없으면 `main`, `master`)이고 보호 브랜치와 현재 체크아웃은 후보에서 빠진다. 리포 루트가 없거나 git 리포가 아니면 종료 2다.

워크트리별 dirty, 원격 상태, 고유 커밋까지 보려면 `python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" list --refresh`를 더한다.

### 3단계: 미푸시 커밋 확인

조사 결과의 `unpushed`에 미푸시 커밋이 있는 워크트리 경로와 커밋 수가 나온다(업스트림이 없으면 어느 원격에도 없는 커밋을 센다). 미푸시 커밋이 있으면 `git show --stat {hash}`로 내용을 보고하고 사용자 확인 후 `git push`한다. 미푸시 커밋이 있는 워크트리는 끊어진 폴더로 분류하거나 삭제하지 않는다.

### 4단계: 끊어진 상태 탐지와 정리 계획 확인

- **깨진 워크트리 등록**: `broken_registrations`(`git worktree list` 경로 중 디렉터리가 없는 항목)
- **끊어진 로컬 폴더**: `orphan_dirs`(`.projects/{repo}--*` 중 해당 리포의 `worktree list`에 없는 항목)

발견 내용을 보고하고 **사용자 확인 없이 절대 삭제하지 않는다**.

```
📦 {repo}
  🌿 머지된 로컬 브랜치: feature/xxx, feature/yyy (N개)
  🌐 머지된 원격 브랜치: origin/feature/xxx (N개)
  💔 깨진 워크트리 등록: .projects/seosoyoung--old/ (N개)
  📁 끊어진 로컬 폴더: .projects/seosoyoung--auth/ (N개)
```

### 5단계: 정리 실행

사용자 확인 후 실행한다.

- **등록된 정상 worktree와 로컬 브랜치**:
  ```bash
  python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" remove {repo} {branch}
  python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" delete-branch {repo} {branch}
  ```
- **깨진 등록만 남은 경우**: 디렉터리 부재와 사용자 승인을 재확인한 뒤에만 `git -C .projects/{repo} worktree prune`을 fallback으로 쓴다.
- **미등록 고아 폴더**: Git 저장소 여부, dirty 파일, 고유 커밋을 먼저 확인하고 삭제하지 않고 `$SCRATCH_WORKSPACE_DIR/.local/trash/repo-cleanup/{timestamp}/`로 이동해 회수 가능하게 둔다.
- **원격 브랜치**: 머지 완료와 보존 상태를 재확인한 뒤 사용자 승인을 받아 삭제한다.

### 6단계: 테스트 실행 (요청한 경우만)

Python(`pyproject.toml`, `setup.py`, `pytest.ini`) / Node.js(`package.json`) 감지 후 실행:

```bash
python -m pytest .projects/{repo}/tests/ --timeout=60 -q 2>&1 | tail -20
pnpm --dir .projects/{repo} test 2>&1 | tail -20
```

단순 오류(import 경로, 타입)는 직접 수정하고, 복잡한 로직이나 아키텍처 변경은 해당 도메인 작업으로 분리한다.

### 7단계: 완료 보고

```
✅ 리포 정리 완료

📦 {repo}
  삭제된 브랜치: ... (N개)
  정리된 워크트리 등록: N개
  제거된 로컬 폴더: ... (N개)

🧪 테스트 (요청한 경우)
  {repo}: ✅ N passed / ⚠️ M failed -> 수정 완료
```

## Windows 주의사항

- Windows에서는 cwd가 가리키는 디렉터리를 삭제할 수 없으므로 워크트리 삭제는 항상 워크스페이스 루트에서 실행한다.
- `rm -rf`는 Git Bash를 사용한다(PowerShell `Remove-Item`은 junction point에서 실패할 수 있음).

## 보호 대상 (절대 삭제 금지)

- `main`, `master`, `develop`, `release` 브랜치
- 현재 체크아웃된 브랜치(`HEAD`)
- 아직 머지되지 않은 브랜치
