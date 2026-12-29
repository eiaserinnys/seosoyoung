---
title: memory-and-standing-instructions.md
description: ''
tags:
- agent-rules
- memory
- pas
source_path: rules/general/memory-and-standing-instructions.md
id: pub_6c7da54b0c13
category: rule
subcategory: common
updated_at: '2026-12-01T17:29:23.176Z'
---

# 기억 색인과 지속 지시에 작업 목록을 넣지 않는다

## 적용 조건

Claude Code 자동 기억(`MEMORY.md`와 `topics/`)에 쓰거나 줄일 때, 퍼시스턴트 에이전트 세션(PAS)의 지속 지시를 더하거나 고칠 때 적용한다.

## 규칙

1. 자동 기억에는 다음 세션이 처음부터 알아야 하는 오래가는 것만 둔다(디렉터가 정한 방침, 되풀이된 실수에서 얻은 교훈, 환경과 도구의 함정).
2. 작업 목록은 넣지 않는다(카드 번호와 상태, 진행 경과, 남은 일, 답을 기다리는 질문, PR과 판 번호). 이는 카드(확인 항목, 상황판, 노트, 인계 요약)와 atom 진행 기록에 이미 있다.
3. 한 프로젝트에만 걸린 작업 규칙과 교훈은 그 프로젝트의 atom 카드나 폴더 지침에 둔다.
4. PAS 지속 지시에는 그 PAS가 매 턴 지킬 역할, 반복 업무, 경계만 둔다. 카드 담당과 경과, 증거, 답을 기다리는 질문은 카드에, 앱과 프로젝트 규칙은 공통 규칙과 atom 결정 카드에 둔다. 시스템이 턴 끝에 그런 항목을 지속 지시로 뽑았으면 정본에 있는지 확인하고 지운다.
