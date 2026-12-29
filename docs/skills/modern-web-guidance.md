---
title: modern-web-guidance
description: '크롬 팀의 웹 플랫폼 구현 가이드(modern-web-guidance)를 명령줄로 찾아 읽고, 우리 결정과 갈리는 곳을 가린다.
  웹 화면 코드(HTML, CSS, 브라우저 JS)를 짜거나 고치기 전에, 특히 대화상자, 팝오버, 폼, 스크롤, 애니메이션, 로딩 성능, 접근성,
  HTML 정화를 다룰 때 사용한다. 무엇을 열고 막을지는 ui-design과 ui-practice가 정하고, 이 스킬은 그것을 짜는 표준 기능과
  폴백을 준다.

  '
tags:
- skill
- common-skill
- modern-web-guidance
- skill-body
source_path: skills/modern-web-guidance
id: pub_e86cebd064de
category: skill
subcategory: common
updated_at: '2026-12-17T08:04:55.114Z'
---

# modern-web-guidance

크롬 팀의 웹 플랫폼 구현 가이드(`GoogleChrome/modern-web-guidance`)를 CLI로 찾아 읽는 절차다. `ui-design`과 `ui-practice`가 화면에서 무엇을 열고 막을지 정하고, 이 가이드는 그것을 어떤 HTML, CSS, 브라우저 JS 기능과 폴백으로 구현할지 알려 준다.

## 언제 쓰나

- **쓴다**: 웹 화면 코드(HTML, CSS, 브라우저 JS) 작성/수정 전(소울스트림 웹, kaleidoscope 쉘 UI 및 client/sandbox HTML, 발행 페이지, 시안 HTML). 대화상자, 팝오버, 메뉴, 툴팁, 폼/검증, 스크롤/스크롤바, 어두운 테마, 애니메이션/전환, 표, 이미지 최적화, LCP/INP/CLS, 접근성, 날짜/시간대, HTML 정화.
- **쓰지 않는다**: 서버, DB, 스크립트, 빌드 설정, 시험 코드, 소울앱(React Native), kaleidoscope 앱 정의 블록, 문구만 변경.
- 구현 참고용이며 세라피엘/코드 검수의 반려 기준이 아니다.

## 명령

```bash
export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest search "<검색어>"
npx -y modern-web-guidance@latest retrieve "<id>[,<id>...]"
```

- `DISABLE_TELEMETRY=1` 필수(미설정 시 검색어와 가이드 id가 구글로 전송됨; Windows는 `npx.cmd`, PowerShell은 `$env:DISABLE_TELEMETRY = "1"`).
- 매주 갱신되므로 `@latest` 사용(무료 도구). 캐시 쓰기 오류 시 `NPM_CONFIG_CACHE=$SCRATCH_WORKSPACE_DIR/.local/tmp/npm-cache` 지정, 오프라인 시 `npx --offline` 1회 시도 후 실패하면 가이드 없이 작성하고 보고에 기재.
- `install`, Claude 플러그인 설치, `.claude/skills` 복사 금지(정본은 atom). `legacy-scan`은 코드베이스 전체 현대화 요청 시만 사용.

## 찾는 법

1. 영어 2~5낱말 「동사 + UI/플랫폼 대상」으로 검색(프레임워크명/내부 이름 제외, 기능별 분리 검색; 예: `"light dismiss dialog"`, `"scroll shadow hint"`, `"ime safe enter submit"`).
2. `description`으로 선택(없으면 `dialog`/`popover`/`table`/`form` 등 부품명으로 1회 재검색, 그래도 없으면 종료).
3. 선택한 가이드와 해당 갈래 큰 가이드(`html`, `css`, `forms`, `accessibility`, `color`, `performance`, `security`)를 `retrieve`로 끝까지 읽는다(긴 출력이 임시 파일로 저장되면 해당 파일 전문 읽기).
4. 바닐라 예시를 React로 옮길 때 새 HTML 속성(`popover`, `commandfor`, `closedby`)을 보존하고 `showModal()` 등은 ref로 호출한다. 작성 후 요구 폴백 누락 여부를 대조한다.

## 브라우저 지원과 폴백

Baseline 「널리 사용 가능」 기능은 폴백 없이 쓰고, 그 외 기능은 가이드 폴백을 함께 구현한다. kaleidoscope 쉘(macOS Tauri)과 iOS 발행 페이지/소울스트림 웹은 WebKit이므로 크롬 전용 기능의 폴백을 빼지 않고, WebKit 미확인 사항은 보고에 남긴다.

## 우리 결정이 먼저

가이드와 우리 정본이 갈리면 우리 정본을 따른다(`ui-practice` 「무엇이 먼저인가」).

| 주제 | 가이드 | 우리 결정 |
|---|---|---|
| Enter 키 | `ime-safe-enter-submit` Enter 전송 / Shift+Enter 줄바꿈 | 소울스트림 웹 입력은 Enter와 Shift+Enter 줄바꿈 / Ctrl/Cmd+Enter 전송(한글 조합 Enter 필터만 차용) |
| 머리 막대 | `content-first-noise-reduction` 스크롤 시 숨김 | 긴 페이지 머리 내비는 상단 고정 유지(한 줄 낮게 두기만 차용) |
| 포커스 표시 | `accessibility` 브라우저 기본 외곽선 우선 | 프로젝트 포커스 스타일(`ui-design` §0 6번) + `:focus-visible`, 3:1 대비, 고대비 `outline` |
| 토스트 | `persistent-toast-notifications` 수동 닫기 | 비차단 알림은 자동 닫힘, 호버/초점 시 정지(`ui-practice` controls-action) |
| 바깥 클릭 닫기 | `light-dismiss-a-dialog` `closedby="any"` | 편집 중 대화상자는 `closedby="none"` + 닫기 확인 |
| 쌓임 순서 | `z-index: 1` 등 리터럴 | 프로젝트 레이어 토큰만 사용 |
| 사용 표기 | 응답 끝 「Modern Web Guidance」 절 | 붙이지 않고 아래 「보고」 한 줄만 기재 |

새 갈림이 있으면 우리 결정대로 구현하고 보고에 가이드 id와 정본을 적는다.

## 보고

PR 본문과 산출 보고에 한 줄로 기재한다(`ui-design` §9 옆, 예: `참고 가이드: dialog, prevent-page-scroll-under-modal-dialog`; 미발견 시 검색어 기재, 압축 후 기억 기재 금지).

## 출처와 라이선스

가이드 본문 CC BY 4.0, 도구 코드 Apache-2.0. 문장을 문서/카탈로그에 옮길 때는 가이드 id와 리포 주소 및 수정 옮김을 표기하고(`ui-practice` 출처 표), 가이드 전체를 atom이나 리포에 복사하지 않는다.

