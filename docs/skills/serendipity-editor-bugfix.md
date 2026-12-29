---
title: serendipity-editor-bugfix
description: '세렌디피티 에디터(Outliner) 버그를 cross-matrix 테스트로 재현(RED)→수정(GREEN)→회귀 확인까지
  TDD로 처리하는 워크플로우. 키보드 조작·블록 연산·커서 이동·콘텐츠 손상 버그 보고 시 사용한다. UI 스타일·서버 사이드 버그에는 쓰지 않는다.

  '
tags: []
source_path: skills/serendipity-editor-bugfix
id: pub_6529c0a7cbaf
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:28.033Z'
---

# 세렌디피티 에디터 버그 수정 워크플로우

세렌디피티 에디터(Outliner)의 키보드 조작, 블록 연산, 커서 동작, 콘텐츠 손상 버그를 TDD(RED -> GREEN -> REFACTOR)로 수정하는 워크플로우다.

## 1단계: 버그 특성화 (대화)

사용자와 질문으로 버그를 정의한다(선택지 나열 금지).
- 재현 시나리오, As-Is, To-Be, 콘텐츠 상태(C1~C12), 특정 조건(위치, 선택 범위, 조합 키).

## 2단계: 브랜치 및 Worktree 설정

`.projects/serendipity` base는 수정하지 않고 `worktree-manager`로 격리한다.
- 브랜치명: `fix/editor-{버그-슬러그}`
- worktree 경로 `{WT}`: `.projects/serendipity--{브랜치-슬러그}`

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" \
  create serendipity fix/editor-{버그-슬러그}
```

## 3단계: RED (실패하는 테스트 추가)

cross-matrix 테스트 인프라(`packages/web/src/components/Outliner/__tests__/cross-matrix/`)에 버그 재현 테스트를 추가한다.
- 구성: `contentStates.ts`(C1~C12), `types.ts`, `testRunner.ts`(`crossTest()`), `blockOps.test.ts`, `clipboardOps.test.ts`, `structureOps.test.ts`, `navigationAndStyle.test.ts`.
- 12개 콘텐츠 상태(C1~C12) x 해당 연산 패턴으로 `crossTest()`를 사용해 성격에 맞는 파일에 추가한다.

```bash
pnpm --dir "{WT}/packages/web" install
pnpm --dir "{WT}/packages/web" exec vitest run src/components/Outliner/__tests__/cross-matrix/blockOps.test.ts
```

FAIL(RED)을 확인한다(이미 통과하면 재현 재검토).

## 4단계: GREEN (코드 수정)

주요 대상(`packages/web/src/components/Outliner/`): `operations/*.ts`, `keyboardHandlers/*.ts`, `OutlinerEditor.tsx`, `NodeEditor.tsx`. 최소한의 코드로 수정 후 해당 테스트 PASS(GREEN)를 확인한다.

## 5단계: 전체 테스트 스위트 확인

```bash
pnpm --dir "{WT}/packages/web" exec vitest run src/components/Outliner/__tests__/cross-matrix/
```

ALL PASS를 확인한다.

## 6단계: 코드 리뷰

diff를 검토한다(사용자가 별도 리뷰 에이전트를 명시한 경우에만 Codex `explorer` 읽기 전용 리뷰 위임). 권고 반영 후 전체 테스트 ALL PASS 재확인.

## 7단계: 커밋, 푸시, PR 및 정리

```bash
git -C "{WT}" add .
git -C "{WT}" commit -m "fix: {버그 설명}"
git -C "{WT}" push -u origin fix/editor-{버그-슬러그}
gh pr create -R eiaserinnys/serendipity -B main -H fix/editor-{버그-슬러그}
```

피위임자는 PR 생성까지 담당하고, 위임자가 검수 및 머지 후 정리한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" \
  remove serendipity fix/editor-{버그-슬러그}
python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" \
  delete-branch serendipity fix/editor-{버그-슬러그}
```

## 콘텐츠 상태 레퍼런스 (C1~C12)

| ID | 설명 | 특징 |
|---|---|---|
| C1 | plain text | `"hello world"` |
| C2 | pageLink 포함 | 내부 링크 노드 |
| C3 | bold 텍스트 | 마크 적용 |
| C4 | bold + pageLink 혼합 | 마크 + 인라인 노드 |
| C5 | 외부 링크 포함 | `<a>` 링크 |
| C6 | heading (h1) | 블록 레벨 서식 |
| C7 | multi-line (hardBreak) | 줄바꿈 포함 |
| C8 | multi-line + pageLink | 줄바꿈 + 인라인 노드 |
| C9 | 빈 블록 | 콘텐츠 없음 |
| C10 | pageLink만 | 텍스트 없이 링크만 |
| C11 | bold + italic + link 복합 | 다중 마크 + 링크 |
| C12 | blockRef 포함 | 블록 참조 노드 |

## 적용 범위

- 대상: 키보드 조작(Enter, Backspace, Delete, Tab, 방향키), 블록 연산(생성, 삭제, 분할, 병합, 이동), 커서 동작, 콘텐츠 손상, 클립보드 연산.
- 제외: UI/스타일 버그(CSS/레이아웃 -> 도메인 개발 스킬), 서버 버그(`debugging` 스킬).
