---
title: verify-before-done.md
description: ''
tags:
- agent-rules
- common
- workflow
- verification
source_path: rules/workflow/verify-before-done.md
id: pub_4e62b1cdbb36
category: rule
subcategory: common
updated_at: '2026-12-01T17:29:23.457Z'
---

# 완료 선언 전 증거 확인

작업 완료나 성공("완료했습니다", "머지됐습니다", "배포/릴리스됐습니다", "테스트 통과")을 선언하기 전에, **신선한 명령 실행 결과**로 증거를 직접 확인한다. 기억, 이전 턴의 출력, 피위임자의 완료 보고는 근거가 아니다.

- 커밋과 머지: `git fetch` 후 `git log`나 `ls-remote`로 원격 상태 실측
- 릴리스와 CI: 태그 SHA와 대상 브랜치 일치, run conclusion, 산출물 존재 조회
- 테스트: 최종 상태의 코드에서 실제 실행한 결과만 인용
- 상태 변경(카드, 설정): 변경 후 재조회로 반영 확인
