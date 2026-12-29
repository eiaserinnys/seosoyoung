---
title: background-tasks.md
description: ''
tags:
- agent-rules
- claude
- common
- background-task
- containment
source_path: rules/background-tasks.md
id: pub_cb9f7a6952aa
category: rule
subcategory: claude
updated_at: '2026-12-01T17:29:22.587Z'
---

# background task 금지 (운영 안전 fence)

Claude Code의 background task는 SDK 한계로 결과 회수가 보장되지 않는다(runner 정상 종료 시 child 동반 종료, 비정상 종료 시 결과 회수 주체 없음).

## 금지

- Bash 도구의 `run_in_background=true`
- Task/Agent/subagent의 background 모드
- `Monitor` 도구 (`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`로 빠지지 않아 러너 금지 도구 목록에 상시 포함됨). ToolSearch로 찾거나, Bash로 Claude CLI를 따로 띄우거나, 러너 금지 목록에서 빼서 되살리지 않는다.
- `nohup`, `disown`, `setsid` 등으로 detached orphan을 만드는 우회

## 대신

- foreground 도구로 수행한다.
- 한 턴에 담기 어려운 장기 작업은 Soulstream 정식 위임 세션으로 넘기고, 필요하면 작업을 쪼개 턴마다 중간 결론을 남긴다.

이 카드를 임의로 지우거나 완화하지 않는다. 해제 조건(tripwire 테스트와 증거 브랜치)은 공통 > rules-rationale > 「background-tasks 배경과 해제 조건」에 있다.
