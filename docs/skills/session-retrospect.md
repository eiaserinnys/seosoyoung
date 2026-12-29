---
title: session-retrospect
description: '소울스트림 세션 기록을 읽으며 실수 패턴과 사용자 피드백을 수집하는 스킬. "실수 패턴", "세션 분석", "지난 세션에서
  피드백" 같은 요청 시 사용.

  '
tags:
- skill
- common-skill
- session-retrospect
- skill-body
source_path: skills/session-retrospect
id: pub_70af06b992a4
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:43.017Z'
---

# session-retrospect

소울스트림 세션 기록에서 실수 패턴과 사용자 피드백을 수집하고, 패턴이 3회 이상 반복되면 규칙/스킬 개선을 제안한다.

## 정본 경로

- 공통 스크립트: `$AGENT_COMMON_FILES_DIR/skills/session-retrospect/scripts/list_unread.py`
- 공통 eval 템플릿: `$AGENT_COMMON_FILES_DIR/skills/session-retrospect/evals/`
- 실행 상태(에이전트별 mutable 데이터, common repo 금지):
  - `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skills/session-retrospect/data/progress.yaml`
  - `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skills/session-retrospect/data/categories/`
  - `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skills/session-retrospect/data/archive/`

## 실행 절차

미읽은 세션 전수 검사가 목표이며 개수/순서 상한(oldest N개 등)을 두지 않는다.

```bash
# 미읽은 세션을 리뷰 대상 / 불확실 / 스킵 권장으로 분류
python3 "$AGENT_COMMON_FILES_DIR/skills/session-retrospect/scripts/list_unread.py"

# 스킵 권장 세션 일괄 기록
python3 "$AGENT_COMMON_FILES_DIR/skills/session-retrospect/scripts/list_unread.py" --mark-skips
```

1. `list_unread.py`로 리뷰 대상 세션을 확인한다.
2. 불확실 세션은 MCP `list_sessions`로 `event_count`를 확인한다.
3. 리뷰 대상 세션은 `mcp__soulstream__get_session_summary(session_id="...")`로 읽는다.
4. `turns[].user_message`에서 교정/지적 패턴을 추출한다(`response_preview`가 잘려 의심되면 `mcp__soulstream__list_session_events(event_types=['user_message'])`로 원문 확인).
5. 카테고리 YAML에 기록하고 `progress.yaml`을 갱신한다.

## 피드백 판별 기준

- 직접 교정: "아니", "아니야", "그게 아니라", "다시", "잘못됐어", "틀렸어"
- 방향 전환: "대신", "그냥", "하지 말고", "말고", "말라고"
- 지적: "왜", "어떻게", "이상해", "이상한데", "왜 이런", "왜 저런"
- 확인 요청: "확인해", "체크해", "다시 봐", "다시 확인"
- 수정 명령: "수정해", "고쳐", "바꿔", "변경해"
- 반복 설명: 같은 내용 재설명 또는 재강조

## 데이터 스키마

카테고리 예시: `path-errors`, `config-errors`, `mock-sync`, `ux-violations`, `requirement-drift`, `miscellaneous`.

```yaml
- id: "{prefix}-{n}"
  session_id: "sess-xxx"
  turn: 3
  description: "실수 내용 설명"
  user_feedback: "사용자가 실제로 한 말"
  context: "작업 맥락"
  count: 1
  status: active
  detected_at: "YYYY-MM-DD"
  resolution:
    type: null
    ref: null
    description: null
```

## 보고 형식

분석한 세션 수, 신규 발견 항목 수, 카테고리별 활성 항목 수, 반복 패턴(3회 이상) 여부와 규칙/스킬 개선 제안을 보고한다.

