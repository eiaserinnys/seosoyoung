---
title: long-term-plan.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules-extra/long-term-plan.md
id: pub_06258d4da615
category: rule
subcategory: extra
updated_at: '2026-12-22T02:29:05.608Z'
---

# 장기 계획 워크플로우

다중 페이즈 작업은 **요청 단위 카드(요청이 시간에 걸쳐 이어지면 여러 장)와 그 순서**로 계획한다. 위임자 측 `work-plan` 스킬이 요구사항을 요청 단위 카드로 나누고, 피위임자 측 `work-plan-execute` 스킬이 작업 세션 단위로 실행한다. 카드 모델의 정본은 `card-work` 스킬(`load_skill(name="card-work")`)이다.

## 계획 세우기

- 사용자가 각각 "됐다"를 말할 요청이 다르면 카드를 나눈다. 카드 하나는 요청 하나다. 리포 하나, PR 하나는 카드가 아니라 작업 세션의 단위다.
- 한 요청 안의 페이즈와 단계는 카드를 더 쪼개지 않고 위임 명세 또는 분석 캐시에 적는다. 카드 `brief`는 공통 `card-work` 스킬의 짧은 요약 형식을 따른다. 페이즈마다 리포나 PR 단위의 작업 세션을 카드에 소속시켜 실행한다.
- 순서는 폴더 안 카드 순서로 둔다(`move_card(card_id, folder_id, after_card_id)`). 뒤 카드의 `brief`에는 선행 카드와 그 산출물을 적는다.
- 수정 파일이 겹치지 않는 작업 세션은 동시에 실행한다. 직렬로 두는 경우는 같은 파일 수정, 앞 작업의 산출물이 뒤 작업의 입력인 경우, 머지와 배포뿐이다. 카드 간에도 `depends_on`은 실제 미완성 선행 산출물이 필요할 때만 유지하며, 선행 카드의 핵심 기반이나 인터페이스 PR이 `main`에 머지되어 후속 카드의 독립 단위가 파일 충돌 없이 착수 가능하면 선행 최종 마무리를 기다리지 않고 병렬 착수한다. 핵심 기능이 동작하는 선행 카드의 자잘한 마이너 수정은 후속 단계 카드 인계로 이월해 전체 검수를 묶어 돌린다.
- 사람 확인이 필요한 단계는 `assignee={"kind":"human"}` 카드로 둔다.
- 요구사항과 설계, 의사결정의 긴 이력은 atom 작업 이력 트리(`work-plan` 스킬)에 남기고, 그 트리의 `카드/`에 소울스트림 카드 id와 제목을 적는다.

## 세션 중단 후 복구

일의 상태는 세션이 아니라 카드에 있다. 세션이 끊겨도 카드는 남는다.

1. 폴더의 카드 목록을 `get_folder(folder_id)`의 `cards` 또는 `list_cards(folder_id, status?)`로 읽어 어느 카드가 어떤 상태인지 파악한다.
2. 이어받을 카드를 `get_card(card_id)`로 읽는다. `brief`(현재 경과와 확정된 결정, 남은 일, 상세 자료 링크), 보고와 질문 및 커멘트, 연결 세션을 읽고 링크된 명세를 확인한다.
3. 연결 세션이 살아 있으면 `send_message_to_session`으로 같은 세션에 잇는다. 끝난 세션이면 `create_agent_session(card_id=...)`로 새 세션을 카드에 붙여 `brief`의 남은 일부터 진행한다.
4. 코드 작업이면 워크트리 상태를 확인한다: `python3 "$AGENT_COMMON_FILES_DIR/skills/worktree-manager/scripts/worktree.py" list`
5. 한도로 끊긴 세션을 재개하면 첫 행동은 WIP 커밋이다.

위임자 세션이 중단된 경우, review 상태 카드의 보고를 다시 읽고 검수(`verify-before-done.md`)부터 재개한다.
