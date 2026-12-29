---
title: soulstream-session
description: '소울스트림 세션 기록 조회 — 목록, 이벤트 열람, 키워드 검색, 요약. 세션 ID가 포함된 요청이나 "이전 세션", "세션
  종료 원인", "세션에서 뭐 했는지" 요청 시 반드시 사용한다.

  '
tags: []
source_path: skills/soulstream-session
id: pub_51cbc3000938
category: skill
subcategory: common
updated_at: '2026-12-01T17:45:43.888Z'
---

# soulstream-session 스킬

소울스트림 MCP(`mcp__soulstream__*`)로 세션 기록을 찾고 읽는다. 세션 탐색은 `search_sessions`를 우선 사용하고, 내용 파악은 원문 이벤트 전수 조회보다 하이라이트, 스토리, 턴 요약을 먼저 사용한다.

## 영구 세션(PAS) 찾기

영구 세션(「서소영 PAS」, 「작업 PAS ○○」 등)을 찾을 때는 `search_sessions`나 `list_sessions` 대신 `list_persistent_sessions`를 호출하고, 고른 항목의 `session_id` 전체를 `send_message_to_session(target_session_id, message)`에 넘긴다.

- 인자 없이 불러 `display_name`과 `agent_name`으로 고른다(`query`는 공백 구분 모든 낱말이 이름, 에이전트, 세션 ID에 포함된 항목 필터).
- 결과 필드: `session_id`, `display_name`, `agent_id`, `agent_name`, `node_id`, `status`, `last_activity_at`, `model_preset`(최근 활동순, 접근 가능 폴더만).
- 메인 PAS는 에이전트 「서소영 (PAS)」의 「서소영 영구 세션」이다. 작업 PAS는 작업 공간과 작업 이름이 붙으며 일반 「서소영」일 수 있다. 요청에 작업 PAS/작업 이름이 없으면 메인 PAS다.
- `status=completed`는 대기 상태이며 메시지를 보내면 깨어난다.
- 세션 ID를 앞 8자로 추측하지 않는다. 송신 결과에 `hint`가 있으면 목록을 다시 확인한다.
- 격리 상자 안 세션(신뢰 프리셋 밖 모델)은 호출자 계열 밖으로 보낼 수 없다(`MCP_POLICY_DENIED: message-recipient`). 재시도하지 않고 부른 세션에 전달을 요청한다.

## 세션 찾기

과거 세션 탐색은 `search_sessions(query, top_k=10, folder_id?)`를 우선 쓴다(제목과 세션 문서 글자 bigram 후보 수집 후 Jev 관련도 판정, 서술형 질의 지원).

- 질의는 고유명사(인물, 캐릭터, 리포, 제품, 글 제목, 모델명)와 한 일을 함께 적는다(예: "하니엘 배포 상태 계약 중심 설계 세션").
- 결과 필드: `session_id`, `title`, `agent_name`, `node_id`, `status`, `task_title`, `relevance`(0~1), `excerpt`, `session_url`. `relevance` 0.6 이상 유력, 0.4 미만 참고용.
- `status=partial`이면 Jev 판정 없는 후보 합산 순서(`relevance=null`)이므로 제목과 `excerpt`로 판단한다.
- 호출 세션 자신은 자동 제외된다.

## 조회 사다리

1. 핵심만 필요: `get_session_highlight(session_id)`
2. 긴 흐름 필요: `get_session_story(session_id, include_highlight=false)` (`include_highlight=true`는 하이라이트 본문 명시 필요 시만)
3. 특정 턴 필요: `get_session_turn_summaries` (`count`, `index`, `range` 모드)
4. 저장 요약에 없는 근거만: `list_session_events`와 `get_session_event`
5. 이벤트가 매우 많고 원문 전체가 꼭 필요할 때만: `download_session_history`로 JSONL 저장

`get_session_summary`는 이벤트 기반 턴 재구성용 레거시 도구이므로 저장 스토리나 하이라이트 대체재로 먼저 호출하지 않는다.

## 배포 호환

MCP 목록에 `search_sessions`가 없으면 `search_session_history`로 찾는다. `get_session_highlight`가 없으면 `get_session_story(session_id)`를 먼저 호출해 `highlight`, `narrative`, `unfolded_turn_summaries`를 읽고, 도구 부재를 데이터 부재로 오인하지 않는다.

## 스토리 응답 판독

`get_session_highlight`와 `get_session_story`의 `source`를 먼저 본다.
- `story`: 저장된 최종 또는 중간 스토리 있음
- `turn_summaries`: 스토리 대신 저장된 턴 요약으로 폴백
- `empty`: 스토리와 턴 요약 모두 없음

`get_session_story`는 `narrative`와 `unfolded_turn_summaries`를, `get_session_highlight`는 스토리 있으면 `highlight`, 없으면 시간순 `turn_summaries`를 반환한다.

## 원문 조각 검색

특정 문장, 오류 메시지, 도구 출력 등 이벤트 원문 조각이 필요할 때만 `search_session_history(query, top_k=10)`(이벤트 본문 BM25)를 쓴다. 결과 메타데이터: `turn_count`(실제 턴 시작 수), `has_turn_summaries`, `has_story_digest`, `has_highlight`. 특정 세션은 `session_ids`, 세션 ID 검색은 `search_session_id=true`, 도구 기록은 `event_types=["tool_start", "tool_result"]`를 명시한다.

## 목록과 식별

- 최근 세션: `list_sessions(limit=20)` / 폴더: `folder_name="..."` / 이름: `search="..."` / 기간: `since`, `until` 쌍(진행 중 세션은 확인 시각을 `until`로 고정)
- 폴더 확인: `list_folders()` / 현재 세션 ID: `soulstream_session.agent_session_id`
- `sess-xxx`는 agent session ID, `llm-xxx`는 내부 LLM session ID다. 이벤트 수를 턴 수로 오인하지 않는다.

## 원문 이벤트 조회

필요한 `event_types`와 기간을 제한한다. `list_session_events`의 `since`와 `until`은 반드시 쌍으로 시간대 오프셋 포함 ISO 8601로 지정한다(한쪽만 넣으면 거절; 진행 중 세션은 확인 시각을 `until`로 고정).

예: `list_session_events(session_id="<대상 세션>", since="<YYYY-MM-DD>T03:00:00+09:00", until="<YYYY-MM-DD>T03:00:00+09:00", event_types=["error"], limit=20, tool_content="omit")`. 특정 이벤트 ID를 알면 `get_session_event`로 단건 조회한다.

- 이벤트 타입: `user_message`, `session_notification`, `intervention_sent`, `result`, `tool_start` / `tool_result`, `context_usage`
- 도구 출력: 기본 `tool_content="truncate"` 유지(이름만 필요하면 `omit`, 전문 필수 시만 `full`).

## 안티패턴

- 세션 탐색에 `search_session_history`부터 호출하지 않는다(`search_sessions` 사용).
- PAS를 `search_sessions`, `list_sessions`, 폴더 목록으로 찾지 않는다(`list_persistent_sessions` 사용).
- `list_session_events`를 필터 없이 반복 순회하지 않는다.
- 이벤트 수를 턴 수로 판단하지 않는다.
- 스토리가 없다고 빈 결과로 단정하지 않는다(`source=turn_summaries` 폴백 확인).
- `include_highlight=true`와 `tool_content="full"`을 습관적으로 쓰지 않는다.
