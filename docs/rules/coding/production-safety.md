---
title: production-safety.md
description: ''
tags:
- agent-rules
- seosoyoung
- claude
source_path: rules/production-safety.md
id: pub_ee7ddcb52b30
category: rule
subcategory: coding
updated_at: '2026-12-08T05:12:37.382Z'
---

# 프로덕션 환경 보호

## 코드 수정과 빌드는 `.projects/`에서만

프로덕션 서비스 디렉토리에서 코드를 수정하거나 빌드하지 않는다. 코드 탐색도 `.projects/` 소스 리포에서 수행한다. 단, 프로덕션에만 있는 정보(배포 버전, 런타임 설정)는 프로덕션 경로에서 읽는다.

## prod venv와 node_modules 오염 금지

`services/*/venv/`나 `services/*/node_modules/`에 워크트리 코드를 `pip install -e`, `pnpm link`, 심링크로 주입하지 않는다. 워크트리 전용 venv를 생성해 사용한다. 부득이 prod venv를 빌려 썼다면 작업 종료 전에 `haniel.yaml`의 `post_pull` hook으로 원복한다.

## 배포와 서비스 조작 금지

구현 세션은 사용자가 명시적으로 요청하지 않는 한 프로덕션 서비스의 배포, 시작, 중지, 재시작을 하지 않는다(머지한 변경의 배포는 위임자가 `soulstream-deploy.md`대로 한다).

- **금지**: SSH나 쉘 명령으로 서비스 직접 조작, 배포 스크립트 실행
- **허용**: `haniel_read_logs`(읽기), `haniel_check_updates`(조회), 코드 푸시(배포 입력)
- **예외**: 사용자가 배포나 재시작을 명시적으로 요청한 경우

## 운영 환경 정보의 정본

서비스 위치, 배포 방식, 포트, 노드 현황은 atom `서비스 운영` 트리(root node)가 정본이다. `.env` 수정, 로그 조회, 명시 요청된 서비스 조작 전에는 세션 컨텍스트의 `current_node_id` 노드 섹션을 먼저 읽는다. 운영 지식이 바뀌면 로컬 파일이 아니라 이 트리를 갱신하고, 변동이 잦은 런타임 상태는 확인 시각과 출처를 함께 남긴다.

## 허용되는 작업

- 로그 확인, 상태 파일 조회(읽기 전용)
- 운영에 필수적인 `.env` 수정
