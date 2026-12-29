---
title: recurring-jobs
description: '소울스트림 예약 작업을 만들고 조회하거나 수정한다. 반복 시각, 한 번 정한 시각, 노드가 붙으면 실행하는 작업을 예약할
  때 사용한다.

  '
tags: []
source_path: skills/recurring-jobs
id: pub_fdd0acfc8997
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:27.863Z'
---

# 예약 작업

소울스트림에서 새 에이전트 세션을 정한 시각이나 노드 연결에 맞춰 실행할 때 쓴다.

카드 담당이 자기 카드의 일을 끝내기 위해 나중에 다시 확인할 때는 1회 예약을 만들지 않고 `set_card_status(status: awaiting_verification, wake_at, waiting_for)`를 쓴다(`card-work` 「상태」).

```link
call: card-work
when: 카드 담당이 자기 카드의 검증을 기다릴 때
```

## 작업 만들기

1. `list_nodes` 등으로 실행 노드와 에이전트, 접근 가능한 폴더를 확인한다. 생성 시 실행 노드는 연결되어 있어야 하며, 트리거 노드는 실행 노드와 달라도 된다.
2. `create_recurring_job`에 공통 필드 `name`, `prompt`, `idempotency_key`, `timezone`(예: `Asia/Seoul`), 실행 `node_id`, `agent_id`, `model_preset`(프리셋 ID 또는 `null`=기본 프리셋), `folder_id`를 준다(기본 활성화, `enabled: false`로 일시정지 생성).
3. 아래 세 조건 중 정확히 하나만 함께 준다. 같은 생성 재시도에는 같은 `idempotency_key`를, 새 작업에는 새 키를 쓴다. 응답의 작업 ID와 버전을 보관하고 `get_recurring_job`으로 확인한다.

### 정한 시각마다 반복

`schedule_expressions`에 5칸 cron 배열(분, 시, 일, 월, 요일; 예: `["0 9 * * 1-5"]`)을 준다. 복수 식의 같은 시각은 한 번으로 합친다. 등록 전 `preview_recurring_schedule`로 다음 5회 시각을 확인한다.

### 정한 시각에 한 번

`run_at`에 오프셋 있는 ISO 8601 미래 시각(예: `YYYY-MM-DDTHH:MM:SS+09:00` 또는 UTC `Z`)을 준다(`timezone` 필수).

### 노드가 붙으면

`event_trigger`에 `type: "node_connected"`를 준다(소울스트림 도구 전용; 웹은 반복/1회, 앱은 반복만 생성 가능).

- `node_id`: 감시할 노드(생략 시 실행 `node_id`).
- `settle_seconds`: 연결 유지 시간(기본 180초, 정수 0~3600).
- `cooldown_seconds`: 직전 트리거 후 대기 시간(기본 3600초, 정수 0~604800).
- `repeat`: 기본 `false`(`true`면 이후 새 연결마다 반복).

```json
{
  "name": "GPU 노드 연결 확인",
  "prompt": "GPU 노드가 연결되면 대상 노드의 상태를 확인하고 결과를 이 폴더에 남겨라. 확인이 끝나거나 접근할 수 없는 이유를 기록하면 종료한다.",
  "idempotency_key": "worker-연결-확인-고유키",
  "timezone": "Asia/Seoul",
  "node_id": "실행할-서버-노드-ID",
  "agent_id": "실행할-에이전트-ID",
  "model_preset": null,
  "folder_id": "결과를-둘-폴더-ID",
  "event_trigger": {
    "type": "node_connected",
    "node_id": "worker-노드-ID",
    "settle_seconds": 180,
    "cooldown_seconds": 3600,
    "repeat": false
  }
}
```

새 세션은 현재 대화를 모르므로 `prompt`에 할 일, 대상, 배경, 결과 위치, 종료 조건을 모두 적는다.

## 실행될 때

- 노드 연결 작업은 감시 노드가 `settle_seconds` 동안 계속 연결돼야 실행된다(이미 연결된 노드는 기존 연결 시점부터 계산). 600초 이내 재연결은 오케스트레이터 재시작 포함 같은 연결로 취급해 중복 실행하지 않는다(`repeat: true`여도 새 연결과 쿨다운 필요).
- 실행 노드가 오프라인이면 `waiting_for_node`로 대기한다(노드 연결과 수동 실행은 붙을 때까지 대기; 시각 반복/1회 실행은 `late_run_window_seconds` 기본 1800초 경과 시 `skipped_late`, 놓친 반복 시각이 여럿이면 허용 시간 내 최근 1회만 실행).
- 같은 작업이 대기 중이거나 진행 중이면 겹쳐 띄우지 않는다(시각/수동은 건너뜀 기록, 노드 연결은 활성 실행 종료 후 재점검).
- `run_at` 1회 작업과 `repeat: false` 노드 연결 작업은 세션 생성 확인 후 작업과 실행 이력이 삭제되므로 결과는 새 세션이 지정 위치에 남기게 한다.

## 조회와 변경

- 목록: `list_recurring_jobs`(`include_archived: true`로 보관 포함), 단건: `get_recurring_job(job_id)`.
- 수정: `update_recurring_job(job_id, expected_version, ...)`. 충돌 시 재조회 후 판단. `enabled: false`/`true`로 일시정지/재개(지난 1회 작업 재개 시 미래 `run_at` 재지정). `event_trigger` 수정은 객체 전체 전달. 반복, 1회, 노드 연결 간 종류 변경은 불가하므로 보관 후 새로 만든다.
- 즉시 1회 실행: `run_recurring_job(job_id, idempotency_key)`(일시정지 중에도 가능; 재시도 시 같은 키).
- 보관: `archive_recurring_job(job_id, expected_version)`(실행 중 세션 미종료).
- 실행 이력: `list_recurring_job_runs(job_id)`에서 `session_id`, `waiting_for_node`, `skipped_late`, `skipped_overlap`, 오류 사유 확인.
