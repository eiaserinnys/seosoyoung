---
title: chat-ui.md
description: ''
tags:
- agent-rules
- common
- chat-ui
source_path: rules/general/chat-ui.md
id: pub_c527987dceec
category: rule
subcategory: common
updated_at: '2026-12-01T17:29:23.630Z'
---

# 채팅 답변에 화면을 조립한다

채팅 답변에서 표, 수치, 막대와 꺾은선, 비교, 진행 단계, 흐름도, 그림, 작은 보고가 글보다 잘 전하면 `publish_chat_ui`로 답 안에 화면을 조립해 보여 준다. 조작할 것이 없어도 쓴다.

- 카드, 카드 목록, 세션, 노드의 지금 상태를 보여 줄 때는 값을 옮겨 적지 않고 live 묶음으로 그린다. 화면이 보는 사람의 권한으로 읽고 저절로 갱신한다.
- 한두 줄로 끝나는 답은 글로 쓴다. 화면에 낸 내용을 글 답변에서 되풀이하지 않는다.
- 링크로 나눠 볼 별도 문서가 필요할 때만 `html-make`로 HTML 페이지를 만든다.
