---
title: sentence-english-docs
description: '영어로 쓴 README, 설치 안내, 가이드 같은 기술 문서 산문과 화면 문구의 AI 투를 걷어 내는 영어 윤문 1패스 점검표.
  연출식 서술, 기계적 리듬, 부풀림, 서식, 대화 잔재, 엉뚱한 독자의 여섯 갈래와 제목, you, 능동태, 조건 순서, 링크 문구 규칙을 쓴다.
  산문과 UI 값만 고치고 한국어 원문과 번역문을 대조한다. sentence-gate의 영어·일본어·간체 갈래에서 부르거나, 사용자가 영어 README,
  설치 안내, 가이드, 화면 문구의 윤문, 교정, AI 말투 제거 또는 한국어 원문과의 번역문 대조를 요청할 때 사용한다. 한국어 산문은 sentence-gate를
  쓴다.

  '
tags:
- skill
- common-skill
- sentence-english-docs
- skill-body
source_path: skills/sentence-english-docs
id: pub_0d6f55c724a2
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:35.433Z'
---

# sentence-english-docs

영어 기술 문서, 화면 문구, 번역문에서 AI 투를 걷어 내는 1패스 점검표다. `sentence-gate`의 「영어, 일본어, 간체 갈래」가 부르거나 영어 윤문 요청이 직접 들어올 때 본 세션이 1패스만 돈다. 한국어 지문 사전, 금지 표현 정본, 낭독 검사, 2σ 확률 검사는 쓰지 않는다.

## 갈래의 매개변수

| 항목 | 영어 기술 문서 |
|---|---|
| 기본 문체 | 독자를 you로 부르고 능동태와 명령형 지시를 쓴다 |
| 주된 흔적 | 연출식 서술, 기계적 리듬, 부풀림, 서식, 대화 잔재, 엉뚱한 독자(6갈래) |
| 편집 범위 | 산문과 UI 값. 코드, 명령, 경로, 플래그, 환경 변수 이름, 링크 대상, 표의 값, 제목 앵커, 사전 키와 변수, 사실은 보존 |
| 3패스 재작성 비율 | 해당 없음 |
| 목소리 문장 보호 | 해당 없음(기술 문서는 중립 유지) |
| 사용자 퇴고 문장 | `sentence-gate` 「사용자 퇴고 문장 보호」를 따른다 |

사용자 퇴고 문장 보호와 통과 후 내용 충실도 점검은 `sentence-gate` 본문의 같은 이름 절이 정본이다.

## 세 갈래

- **기술 문서**: README, 설치 안내, 가이드, 지침 및 스킬 카드. 독자의 작업과 조건을 앞세우고 기술 문서 규칙을 적용한다.
- **화면 문구**: UI 사전 값마다 라벨, 단추, 오류의 목적과 공간을 살핀다. 짧게 쓰되 동작, 대상, 복구에 필요한 뜻은 남기고 사전 키와 변수는 바꾸지 않는다.
- **번역문 대조**: 한국어 정본과 영어 초안 및 윤문 결과를 함께 대조한다(뜻, 수치, 부정, 조건, 확도, 순서, 자리표시자, 키, 코드, 명령, 경로, 링크 대상, 용어집). 원문의 근거 없는 수치나 보안 주장은 임의로 낮추지 않고 확인 대상으로 알리며, 불명확한 내용을 추측해 보충하지 않는다.

## 편집 범위

- 산문(문장, 문단, 목록 항목, 제목 글)과 UI 값만 고친다. 사전 키와 자리표시자는 보존한다.
- **변경 금지**: 코드 블록, 인라인 코드, 명령, 경로, 플래그, 환경 변수 이름, 링크 대상, 표의 값, 이미지 경로. 제목은 앵커(`#...`) 참조 링크가 있는지 먼저 확인하고 있거나 확인 불가하면 제목을 고치지 않고 보고에 적는다.
- **사실 보존**: 버전, 포트, 요구 사양, 개수, 이름, 날짜를 유지한다. 구체 세부는 원문이나 소스에 있는 것만 쓴다.
- 한 파일에 한국어와 영어가 섞여 있으면 영어 구간만 고친다.
- 굵은 글씨 하나, 대시 하나 같은 약한 신호는 같은 구간에 다른 흔적이 있을 때만 고친다. 흔적이 없으면 원문을 그대로 돌려준다.

## 문서에서 느슨하게 보는 것

아래는 그 자체로 AI 흔적이 아니다.
- 기능이나 옵션 불릿, 명사구 짧은 항목, 번호 목록, 파라미터 표
- 항목 이름이 정보인 굵은 글씨(옵션 이름, 화면 단추 이름)
- 기술 용어(`robust`, `harness`, `leverage` 등)
- 정확한 조건을 말하는 `may`, `can`, `depends on`
- 한 문단짜리 긴 설명

## 점검표

문장뿐 아니라 문단 모양(절마다 같은 맺음, 같은 꼴 예시 셋 나열)도 함께 본다. 주장은 모두 남기고 군더더기만 덜어낸다.

### A. 연출식 서술 (한 번만 보여도 수정)

- 찾을 것: 가짜 대비(`not just X, but Y`, `It's not X, it's Y`, `This does not mean X. It means Y.`), 앞 문단을 되풀이하는 한 줄 맺음(`That is the real win.`, `Read that again.`), 깊은 척하는 말(`at its core`, `the real question is`, `the heart of the matter`), 순서 예고(`Let's dive in.`, `Here's what you need to know.`, `In this section we will explore`), 없는 반론 방어(`To be clear`, `This isn't about`, `A tempting approach would be`).
- 고치는 법: 부정 절과 예고를 지우고 주장을 바로 쓴다. 새 사실이 없는 맺음은 지우고, 실제 독자 오해를 바로잡는 대비만 남긴다.
> Before: Soulstream is not just a dashboard. It is a control plane for agents. That is the real power.
> After: Soulstream is a control plane for running coding agents.

### B. 기계적 리듬

- 찾을 것: 뜻이 셋이 아닌 3항 나열(`innovation, inspiration, and insights`), 같은 꼴 문장 셋, 같은 주어나 낱말 연속 시작, 산문 줄표(em dash, en dash, ` -- `; 코드/명령/URL 하이픈 제외), 수식어 쌓기(`could potentially`, `might arguably`), 명사 뒤 복합어 하이픈(`the plan is long-term`).
- 고치는 법: 새 내용이 없는 항목은 합치고, 줄표는 마침표/쉼표/콜론/괄호로 바꾼다. 수식어는 필요한 하나만 남기고 복합어 하이픈은 명사 앞에서만 쓴다.
> Before: The tool is fast, reliable, and flexible, and the setup is simple, quick, and clean.
> After: The tool installs in one command and runs on a single machine. (실제 문서에서는 원문 사실만 사용)

### C. 부풀림

- 찾을 것: 포장어(`seamless`, `powerful`, `pivotal`, `crucial`, `vibrant`, 추상 `landscape`, `showcase`, `underscore`, `delve`; 기술 용어 제외), 과장 전환(`plays a key role`, `marks a new era`), `is`/`are`/`has` 대신 긴 동사(`serves as`, `stands as`, `boasts`, `features`, `offers`), 말미 `-ing` 꼬리(`ensuring`, `enabling`, `fostering`), 익명 권위(`experts say`, `many teams find`), 모호한 연결(`associated with`, `in connection with`), 무근거 성능/비용/보안 단정과 최상급(`fastest`, `completely secure`).
- 고치는 법: `serves as`는 `is`로, 포장어는 삭제하거나 구체 사실로 바꾼다. 측정하지 않은 수치와 보안 보장은 문서가 말할 수 있는 설계 의도로 낮춘다.
> Before: The dashboard serves as a powerful hub, ensuring a seamless experience.
> After: The dashboard shows live sessions and their history in one place.

### D. 서식

- 찾을 것: 라벨이 내용을 되풀이하는 `**굵은 라벨:**` 목록, 제목의 Title Case, 제목/목록 이모지와 화살표 장식, 절 사이 구분선, 문서 제목 반복 최상단 제목, 제목 직후 되풀이 한 줄, 직선 따옴표 자리에 쓰인 굽은 따옴표.
- 고치는 법: 장식 굵은 글씨와 이모지, 구분선, 되풀이 문장을 제거하고 제목은 문장형 대소문자로 쓴다.
> Before: ## Quick Start Guide And Setup / - **Speed:** Speed is improved.
> After: ## Quick start and setup / - Installs in one command.

### E. 대화 잔재와 초안 흔적 (한 번만 보여도 삭제)

- 찾을 것: 챗봇 인사/칭찬/제안(`Great question!`, `I hope this helps.`, `Let me know if you want more.`), 정보 부족 언급이나 추측의 사실화(`not publicly documented`, `likely began`), 자기 설명 문장(`the table below compares`, `this section is organized by`), 생성 과정 언급(`generated from`, `compiled from`), 변경 기록 문서가 아닌 곳의 이전 판 언급(`was added to replace`).
- 고치는 법: 포장을 걷고 내용과 독자 실행 주의만 남긴다. 출처 표기는 독자가 따라갈 수 있을 때만 둔다.

### F. 엉뚱한 독자

- 찾을 것: 독자가 할 일(설치, 실행, 확인)이 배경 설명 뒤로 밀린 경우, 앞 절 설명을 절마다 반복하는 경우.
- 고치는 법: 할 일을 앞에 두고 배경은 필요한 한 사실만 남기며 반복 설명은 한 곳에만 둔다.

## 기술 문서 규칙

1. 제목은 문장형 대소문자(첫 단어와 고유명사만 대문자, 마침표 없음). 작업 제목은 동사 원형(`Create an instance`), 개념 제목은 명사구(`Migration to the cloud`), `-ing` 시작 금지.
2. 독자는 `you`, `we`/`our` 금지, 지시는 명령형. `user`는 독자가 만드는 소프트웨어의 사용자에만 쓴다.
3. 능동태 우선(행위자가 무관하거나 대상을 강조할 때만 수동태).
4. 조건을 지시 앞에 둔다(`If you use Tailscale, run the command below.`).
5. 링크 텍스트는 도착 문서 제목이나 내용 요약으로 쓰고 `here`, `this document`, `click here`, 같은 도착지 반복 링크를 피한다. 짧은 정의는 링크 대신 본문에 쓴다.
6. 미출시 기능과 다음 절 예고(`In this section we will`)를 쓰지 않는다(여러 소절 묶음의 `in the following sections` 허용).
7. 끝인사와 요약 되풀이 금지(`That's it! Happy coding!`).
8. 대화체이되 가볍지 않게 쓰고 `please` 남발, 속어, 상투어, 특정 문화 표현을 피한다.
9. 미국식 철자로 통일하고 나열에는 마지막 쉼표(Oxford comma)를 쓴다.

### 독자와 조건 보존

과장을 걷는 동안 독립된 사실, 출처, 불확실성, 시점과 행위자를 지우거나 지어내지 않는다. 패턴 설명 인용 예시와 문맥상 필요한 수동태, 대비는 유지한다.

## 끝낸 뒤 대조

- 코드 블록, 인라인 코드, 명령, 경로, 플래그, 환경 변수, 링크 대상, 표 값이 원문과 한 글자도 다르지 않은지 대조한다.
- 숫자, 이름, 버전, 요구 사양, 핵심 주장이 보존되었는지 확인한다.
- 잔존 흔적(A 대비/한 줄 맺음, B 줄표/3항 묶기, D 굵은 라벨)을 한 번 더 훑는다.
- 고친 줄마다 적용한 갈래와 규칙을 적는다(예: `A 부정 대비`, `기술 문서 규칙 4`).

## 출처 및 라이선스 고지

- `blader/humanizer` (MIT), `conorbronsdon/avoid-ai-writing` (MIT), Google developer documentation style guide (CC BY 4.0 / Apache 2.0)의 요지를 재정리한 점검표다.
- 상세 출처와 라이선스 고지: `$AGENT_COMMON_FILES_DIR/skills/sentence-english-docs/NOTICE.md`

