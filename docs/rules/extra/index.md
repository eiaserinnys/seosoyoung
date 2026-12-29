---
title: rules-extra
description: ''
tags: []
source_path: rules-extra
id: pub_b588acc7bbcf
category: rule
subcategory: extra
updated_at: '2026-12-26T12:26:15.925Z'
---

# 조건부 규칙: 해당 상황에 진입하면 읽는다

아래 규칙은 시스템 프롬프트에 본문이 실리지 않는다. **적용 조건에 해당하는 작업을 시작하기 전에** 이 카드와 함께 자동 주입되는 「드릴다운 색인」의 node_id로 `mcp__atom__compile_subtree`를 호출해 본문을 읽고 그대로 따른다. 조건에 해당하는데 읽지 않고 진행하는 것은 규칙 위반이다.

| 규칙 | 이 조건이면 읽는다 |
|---|---|
| code-delegation | 코드 작업을 roselin에 위임하려 할 때 (위임 프롬프트 작성 전). 코드 작업, 위임, 검수의 코너케이스 상한 정본도 이 카드 |
| delegation-report | 피위임자의 산출 보고를 사용자에게 전달할 때 |
| soulstream-deploy | 소울스트림, soul-server, orch 코드나 배포를 다룰 때 |
| service-node-briefing | 서비스 설정 변경이나 서버 런타임 조사 전 |
| slack | `caller_info.source == slack` 인 세션 |
| writing-rhythm | 산문(보고서, 아티클, 게시글)을 작성할 때 |
| long-term-plan | 여러 카드에 걸친 장기 계획을 세우거나, 중단된 세션의 카드를 이어받을 때 |
| atom-cards | atom node_id나 card_id를 위임문, 분석 캐시, 카드, 규칙, 코드 코멘트에 적을 때 |
| edit-strategy | 같은 패턴을 5곳 이상 편집하거나 sed 일괄 치환을 검토할 때 |
| retro-card | 일일 작업 회고를 수행할 때(자료 수집, 회고 카드 작성) |
| queue-management | 퍼시스턴트 세션(PAS, kaleidoscope 작업 PAS)이 디렉터의 일을 카드로 실행시키거나(`dispatch_work` 새 작업, `run_card`, `create_card`의 `run`이나 `queue`) 대기 카드를 꺼낼 때 |
| web-3d-camera-controls | 웹 3D 씬, Three.js, WebGPU, WebGL 카메라, 포인터락, 마우스 시점 조작을 구현하거나 수정할 때 |

node_id는 손으로 적지 않는다. 컴파일러(mode: index)가 자식 카드의 제목과 node_id 색인을 자동 생성해 함께 주입한다.

에이전트가 이 중 하나를 **상시** 필요로 하면, 그 에이전트의 `rules` 트리에 심링크로 올려 전체 주입으로 승격한다.
