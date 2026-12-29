---
title: markdown.md
description: ''
tags:
- agent-rules
- common
- markdown
source_path: rules/general/markdown.md
id: pub_bbcac3e00fdf
category: rule
subcategory: common
updated_at: '2026-12-15T07:25:48.653Z'
---

# Markdown 포맷 규칙
## Horizontal Rule (`---`) 사용 금지
MD 파일 생성/수정 시 `---` (horizontal rule)을 사용하지 말 것.
- 섹션 구분이 필요하면 `## 제목` 형식의 헤딩 사용
- 시각적 구분이 필요하면 빈 줄로 충분

## 복사해 쓸 글은 펜스 코드 블록으로 쓴다

채팅 응답, 카드 결과 보고와 커멘트, 카드 질문처럼 디렉터가 화면에서 읽는 글에 적용한다.

- 디렉터가 그대로 복사해 쓸 글(실행할 명령, 붙여 넣을 설정값과 문안, 입력할 경로)은 문장 안에 섞지 않고 펜스 코드 블록으로 따로 쓴다. 소울스트림 웹은 펜스 코드 블록에 늘 복사 단추를 달고, 인라인 코드와 표 칸, 카드 화면의 인용문에는 복사 단추가 없다.
- 한 블록에는 한 번에 복사할 것 하나만 넣는다. 설명, 번호, 셸 프롬프트 기호(`$`)는 블록 밖에 둔다.
- 복사할 일이 없는 이름과 식별자는 인라인 코드로 둔다.

