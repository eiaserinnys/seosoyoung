---
title: serendipity-write
description: 'Serendipity 문서의 블록 조회, Markdown→블록 변환, 문서 갱신, 프로젝트 위키 갱신, Phase 보고를
  수행하는 쓰기 스킬.

  "세렌디피티에 작성", "Serendipity 문서 수정", "프로젝트 위키 갱신", "블록 가져와", "phase 보고" 같은 요청 시 사용한다.

  '
tags:
- skill
- common-skill
- serendipity-write
- skill-body
source_path: skills/serendipity-write
id: pub_e47617dc2f79
category: skill
subcategory: common
updated_at: '2026-06-15T12:29:21.667Z'
---

# serendipity-write

Serendipity 문서를 읽고 쓰는 공통 CLI 묶음이다. Markdown을 블록 구조로 변환하거나, 기존 블록을 조회하고, 프로젝트 위키와 Phase 보고 문서를 갱신할 때 사용한다.

## 실행 경로

```bash
python3 $AGENT_COMMON_FILES_DIR/skills/serendipity-write/scripts/fetch_blocks.py --help
python3 $AGENT_COMMON_FILES_DIR/skills/serendipity-write/scripts/write_serendipity.py --page-id <page_id> --stdin
python3 $AGENT_COMMON_FILES_DIR/skills/serendipity-write/scripts/update_project_wiki.py <args>
python3 $AGENT_COMMON_FILES_DIR/skills/serendipity-write/scripts/report_phase.py <args>
```

쓰기 전 검증이나 형식 확인에는 `write_serendipity.py --dry-run`을 사용한다.

```bash
python3 $AGENT_COMMON_FILES_DIR/skills/serendipity-write/scripts/write_serendipity.py --page-id <page_id> --stdin --dry-run
```

Windows처럼 `python3` 명령이 없는 환경에서는 `python`을 사용한다.

## 공유 모듈

둘 이상 스킬이 쓰는 모듈만 lib로 승격했다.

- `$AGENT_COMMON_FILES_DIR/lib/serendipity_api.py`
- `$AGENT_COMMON_FILES_DIR/lib/markdown_to_blocks.py`

`fetch_blocks.py`, `report_phase.py`, `update_project_wiki.py`, `write_serendipity.py`는 serendipity-write 전용 CLI라 스킬 scripts에 둔다.

## 사용 원칙

- 실제 Serendipity 쓰기 작업은 명시 요청이 있을 때만 실행한다.
- 스모크 테스트는 `--help`, 인자 누락, `--dry-run`처럼 외부 API 실호출이 없는 경로로 한다.
- 배포, 서비스 재시작, `agents.yaml` 수정은 이 스킬의 범위가 아니다.
