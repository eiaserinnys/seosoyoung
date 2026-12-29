---
title: docgen
description: 'Python/TypeScript 프로젝트 소스를 정적 분석하여 ARCHITECTURE.{hash}.md 아키텍처 맵을 생성하는
  공용 스킬. 코드 탐색 전 구조 요약이 필요하거나 "아키텍처 맵", "docgen", "문서 생성" 같은 요청 시 사용.

  '
tags:
- skill
- common-skill
- docgen
- skill-body
- SKILL.md
source_path: skills/docgen
id: pub_5a68c191a31a
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.917Z'
---

# docgen (아키텍처 맵 자동 생성)

Python/TypeScript 소스를 정적 분석해 `{project_path}/.docs/ARCHITECTURE.{git_short_hash}.md`를 생성한다. 재생성 시 기존 `ARCHITECTURE.*.md`는 자동 삭제된다.

## 사용법

```bash
# Python (project_path: pyproject.toml이 있는 프로젝트 루트 절대 경로)
python3 "$AGENT_COMMON_FILES_DIR/skills/docgen/scripts/generate.py" <project_path>

# TypeScript (src_subdir 기본 자동 탐지: src -> client -> 프로젝트 루트)
node "$AGENT_COMMON_FILES_DIR/skills/docgen/scripts/ts_generate.js" <project_path> [src_subdir]
```

## 요구사항

- Python: Python 3.9+ (`ast.unparse`)
- TypeScript: Node.js 16+, 프로젝트 `node_modules`에 `typescript` 필요
- git (해시 조회용, 없으면 `"nogit"` 폴백)

## 출력 구조

### Python (`generate.py`)

```markdown
<!-- docgen: commit={hash} -->
# {패키지명} Architecture Map
## Module Groups        (디렉토리별 모듈 그룹 + __init__.py docstring)
## Entry Points & Flows (진입점 + 1-hop import 체인)
## HTTP API Endpoints   (METHOD path -> func() 파일 L줄번호)
## Dependency Graph     (허브 모듈 + 전체 방향 그래프)
## Impact Map           (역방향 의존성)
## Module Details       (클래스/함수 시그니처 + 타입 힌트 + docstring 첫 줄)
```

### TypeScript (`ts_generate.js`)

```markdown
<!-- docgen: commit={hash} -->
# {프로젝트명} Architecture Map (TypeScript)
## Interfaces & Types   (인터페이스/타입 별칭 필드)
## React Components     (컴포넌트 이름 + props 타입)
## HTTP API Calls       (fetch/axios URL 목록, 중복 제거)
## Zustand Stores       (스토어 이름 + 인라인 타입 리터럴 필드)
```

## 패키지 감지 (Python)

1. `pyproject.toml`의 `[project] name`에서 패키지명 추출(하이픈 -> 언더스코어)
2. `[tool.setuptools.packages.find] where`로 소스 루트 결정(없으면 `src/` -> 프로젝트 루트)
3. `pyproject.toml`이 없으면 `__init__.py`가 있는 첫 디렉토리를 패키지로 사용

## 코드 탐색 연동

1. `glob "{project}/.docs/ARCHITECTURE.*.md"`로 파일 확인
2. 파일명 해시와 `git -C {project} rev-parse --short HEAD` 비교
3. 일치하면 Read, 불일치 또는 미존재면 `generate.py` 실행 후 Read
4. 오류 시 건너뛰고 일반 탐색 진행

자동 생성물이므로 `.gitignore`에 `.docs/ARCHITECTURE.*.md`를 추가한다.

## 진입점 탐지 패턴과 제한사항

- 탐지 패턴: Slack Bolt(`@app.event/command/action`), FastAPI/Flask(`@router.get/post` 등), Click(`@click.command/group`), `if __name__ == "__main__"`
- 흐름 추론은 import 기반 1-hop, 출력 경로는 `{project}/.docs/` 고정
- TypeScript: `fetch`/`axios` 정적 문자열 URL만 정확 탐지(동적 URL은 template literal 표기), Zustand store는 인라인 타입 리터럴만 필드 추출(타입 참조는 `"(see type)"`)

