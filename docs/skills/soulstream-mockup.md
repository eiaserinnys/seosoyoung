---
title: soulstream-mockup
description: '소울스트림 화면 시안을 손으로 그린 HTML 대신 실제 컴포넌트와 CSS로 만들어 pages에 드래프트로 발행하고, 동의
  뒤 검수 창 견본으로 옮기는 순서. "시안 만들어줘", "목업 발행", 화면이나 구성 변경에 디렉터의 동의를 구할 때 사용한다. 보고서 같은 일반
  HTML은 html-make와 html-publish다.

  '
tags:
- skill
- common-skill
- soulstream-mockup
- skill-body
source_path: skills/soulstream-mockup
id: pub_137bfb0129ce
category: skill
subcategory: common
updated_at: '2026-12-01T17:45:44.036Z'
---

# 소울스트림 화면 시안 만들기

소울스트림 화면 시안은 손으로 그린 HTML이 아니라 실제 컴포넌트와 실제 CSS로 만든다. 시안 전용 진입점에 컴포넌트를 올려 정적 묶음으로 빌드하고, pages에 드래프트로 발행해 디렉터 동의를 구한다.

## 왜 이렇게 하나

밝은 테마 유리 테두리의 배경 의존이나 `.v3-shell` 내부 `--v3-*` 토큰처럼 값이 동작하는 환경까지 옮겨야 실제 화면과 어긋나지 않으며, 동의받은 시안 컴포넌트가 그대로 구현 출발점이 된다.

## 언제 쓰나

- 화면, 구성, 배치 변경에 디렉터 동의나 선택을 구할 때(`card-work` 「디렉터 동의용 시안」, `ui-design.md` 10절).
- 쓰지 않는 때: 보고서나 문서용 일반 HTML(`html-make`, `html-publish`), 검수 창에 이미 있는 구성의 구현, 소울스트림 외 프로젝트.

## 준비

- 해당 카드의 워크트리에서 작업한다(시안 폴더는 브랜치에만 두고 `main`에 남기지 않음).
- 빌드와 발행은 `hub-node`에서 수행하며 무거운 명령은 `heavy_verify.py`로 실행한다.
- 명령과 파일 구조 정본: 웹 `unified-dashboard/mockups/README.md`, 앱 `soul-app/mockup/README.md`.
- 발행 옵션은 `html-publish` 「폴더 묶음 발행」을 따른다.
- 시안도 실제 화면과 같은 기준을 적용한다. 아래 카탈로그 루트와 해당 컨트롤 갈래를 읽고 만든다.

```link
pick: catalog
axis: [ui.practice]
note: 시안에 든 배치와 컨트롤의 갈래를 읽는다
```

## 웹 시안의 순서

### 1. 견본 폴더를 복사한다

- `unified-dashboard/mockups/proof-343`을 `mockups/<이름>`으로 복사한다.
- `index.html`의 제목, 설명, `og:url`, `og:image` 슬러그를 추측하기 어려운 새 슬러그로 수정한다(예: `mockup-<주제>-<카드 번호>-<임의 네 글자>`).
- 미리보기 그림 `og.png`(1200x630)를 같은 폴더에 둔다.

### 2. 실제 컴포넌트를 올린다

- `frame.tsx`에서 실제 컴포넌트를 import해 `mountMockup(...)`에 넘긴다.
- 같은 역할의 기존 컴포넌트를 쓰고, 새 구성은 시안 파일이 아닌 `client/` 아래 실제 컴포넌트로 작성한다.
- 색, 글자 크기, 간격을 시안 파일에 새로 적지 않는다(필요 값이 없으면 토큰이나 컴포넌트 문제로 위임자에게 보고).
- 컴포넌트가 쓰는 CSS 파일을 실제 화면과 같은 순서로 `frame.tsx`에 import한다(화면 전체는 최상위 컴포넌트 import).
- 글이 없는 안을 먼저 그리고, 없으면 상태를 알 수 없는 글만 더한다(`ui-design.md` 0절 9번).

### 3. 견본 데이터와 가짜 응답을 준다

- 데이터는 props로 주며 검수 창 견본(`client/v3/components-review-fixtures.ts`)을 우선 사용한다.
- 서버 호출 컴포넌트는 `mockApi({ "GET /api/...": 응답 })`과 `mockImages(...)`로 등록하고, 빌드 후 열어 콘솔과 `window.__mockupUnmocked`가 비었는지 확인한다.
- 화면 전체 시안은 해당 화면 응답만 `e2e/v3-visual-fixtures.ts`에서 가져와 등록한다(두 번째 시안에서 중복되면 공용으로 이전).
- 자주 쓰는 상태와 실패 사례(긴 제목, 여러 항목, 빈 목록, 좁은 폭)를 견본 데이터로 넣는다.

### 4. 빌드해서 드래프트로 발행하고 검수받는다

```bash
MOCKUP=<이름> vite build --config vite.mockup.config.ts
python3 $AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/publish.py \
  --dir dist-mockups/<이름> --doc <slug> --title "<제목>" --draft --review-path frame.html
```

- `unified-dashboard` 폴더 기준으로 빌드하며 `--review-path frame.html`을 지정해야 코멘트 버튼이 본문에만 붙는다.
- 발행 주소를 브라우저로 직접 열어 ①검수 창 견본과 모양 일치(불일치 시 CSS 누락) ②실패 요청 없음 ③코멘트 버튼 본문 1개만 존재를 확인한다.
- 같은 워크트리와 발행 주소로 세라피엘 검수를 받고 통과 후에만 카드에 주소와 캡처를 붙여 동의를 구한다.

  ```link
  call: selaphiel-review
  when: 발행한 시안의 세라피엘 검수를 맡길 때
  ```
- 시안임을 명시하고 운영 화면에 연결하지 않는다. 수정 시 같은 슬러그와 `--review-path`로 재발행한다.

### 5. 동의 뒤에 견본으로 옮기고 시안 폴더를 지운다

- 동의받으면 같은 브랜치 컴포넌트로 구현하고, 동의받은 구성을 검수 창 견본(운영과 같은 props/상태)으로 옮긴 뒤 `mockups/<이름>`을 삭제하고 PR을 올린다.
- 동의받지 못하면 브랜치를 버리고 발행 주소는 카드 노트에 남긴다.

## 앱 시안

React Native 앱 컴포넌트를 웹용으로 내보내 발행한다.

- `soul-app/src/mockups/proof-343`을 복사하고 `src/mockups/index.ts`에 등록한 뒤 `MockupShell` 안에 실제 컴포넌트를 올린다.
- 묶음 안에 주소가 들어가므로 슬러그를 먼저 정한다.

```bash
MOCKUP=<이름> MOCKUP_BASE_URL=/d/<slug> npm --prefix soul-app run export:mockup
python3 $AGENT_COMMON_FILES_DIR/skills/html-publish/scripts/publish.py \
  --dir soul-app/dist-mockups/<이름> --doc <slug> --title "<제목>" --draft
```

- `soul-app`은 pnpm 밖의 npm 프로젝트이므로 워크트리는 `setup=none`으로 만들고 `NODE_ENV=development npm --prefix soul-app ci --include=dev`를 실행한다.
- 앱 시안은 바깥 틀이 없으며 어두운 테마는 `?theme=dark`를 붙인다.
- 실기기 차이 4가지(웹 확인을 실기기 확인으로 적지 않음): iOS 유리 효과 웹 대체, 시스템 알림창과 액션 시트 미표시, 키보드 없음, 보는 기기 시스템 글꼴.

## 보는 법

- `index.html`: 상단 막대에서 테마와 화면 폭(맞춤, 휴대폰 390, 태블릿 820, 데스크톱 1440) 전환(주소에 저장).
- `frame.html?theme=light|dark`: 본문만 열기(실기기용).
- `?glass=css`: WebGL 유리 대신 CSS 유리만 사용.

## 알아둘 것

- 코멘트 버튼은 본문 오른쪽 아래 고정이므로 그 자리 버튼 가림 여부를 캡처로 확인한다.
- 좁은 창에서 「데스크톱」 폭이 무거우면 `?glass=css` 주소를 안내한다.
- 운영 주소 직접 임베드 견본(`/persistent` 등)은 정적 묶음에서 동작하지 않으며 실시간 스트림은 무응답이다.
- 묶음 한도: 파일 200개, 50MB(웹 시안 약 76개, 15MB).
- 운영 빌드 비교(README 「운영과 같은지 확인」)는 `mockups/_shell`이나 빌드 설정 변경 시에만 실행한다.
- Safari, Firefox, 실기기 미확인 항목은 보고의 못 본 것에 적는다.

## 마치기 전에

- 시안 파일에 새 색, 글자 크기, 간격이 없는가
- 발행 주소가 열리고 검수 창 견본과 같으며 `window.__mockupUnmocked`가 비었는가
- 코멘트 버튼이 본문에만 있는가
- 세라피엘 검수 통과 후 카드에 주소와 캡처를 붙였는가
- 동의 후 검수 창 견본으로 옮기고 시안 폴더를 지웠는가
- 워크스페이스에 `.claude/skills`나 `SKILL.md` 사본을 만들지 않았는가(정본은 atom)
