---
title: bash-timeout.md
description: ''
tags:
- agent-rules
- common
- claude
source_path: rules/general/bash-timeout.md
id: pub_34af160dec61
category: rule
subcategory: common
updated_at: '2026-12-09T19:30:51.166Z'
---

# Claude Code Bash 호출은 570초 안에 끝낸다

## 적용 조건

Claude Code Bash 도구로 빌드, 시험, 설치, 캡처를 부르거나 기다릴 때(sleep, 폴링) 적용한다.

## 규칙

1. Bash 도구는 한 호출을 600초에서 끊는다.
2. 한 호출 안에서 기다릴 수 있는 시간을 모두 더해(명령마다의 `--timeout`과 `timeout N`, sleep, 반복 횟수 x 간격) 570초 안으로 잡고, 넘으면 호출을 나눈다. 오래 걸리는 명령을 `&&`나 `;`로 여럿 잇지 않는다. Bash 도구 `timeout`은 그 합계보다 10초 이상 크게 준다.
3. PR, CI, 배포를 기다리는 폴링도 한 호출을 570초 안에서 끝내고, 더 기다릴 때는 다음 호출로 다시 부른다. 끝을 정하지 않는 명령(`gh pr checks --watch` 등)에는 `timeout 540`을 붙인다.
4. 570초 안에 끝나지 않는 검증은 시험 파일이나 묶음으로 쪼개 호출마다 하나씩 돌린다.
