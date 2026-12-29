---
title: korean-literals.md
description: ''
tags:
- agent-rules
- common
- json
- unicode
source_path: rules/general/korean-literals.md
id: pub_7e8d36804063
category: rule
subcategory: common
updated_at: '2026-05-27T00:12:06.327Z'
---

# 한글 이스케이프 금지

## 적용 조건

JSON 데이터, MCP 호출 인자, 코드, 문서, 설정 파일 등 한글 문자열을 작성하는 모든 상황에 적용한다.

## 규칙

한글은 `\uXXXX` 같은 이스케이프 시퀀스로 직접 작성하지 않고 UTF-8 한글 그대로 쓴다. 직렬화 옵션을 고를 수 있다면 원문 유니코드를 보존하는 설정을 사용한다.

외부 시스템이 ASCII 이스케이프를 강제한다고 판단되는 경우에도 임의로 바꾸지 말고, 작업 전에 사용자 확인을 받는다.

