---
title: web-fetch
description: 'URL에서 웹 아티클, PDF, YouTube 자막, Twitter/X 트윗·스레드 콘텐츠를 추출하는 공용 스킬.

  "이 글 읽어줘", "URL 내용 요약해줘", "링크 분석해줘", "이 트윗 읽어줘", "web fetch" 같은 요청 시 사용한다.

  '
tags:
- skill
- common-skill
- web-fetch
- skill-body
source_path: skills/web-fetch
id: pub_d97d715529c0
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:36.382Z'
---

# web-fetch

URL에서 콘텐츠(웹 아티클, PDF, YouTube 자막, Twitter/X 트윗과 스레드)를 추출한다. GitHub 리포 분석은 해당 리포 분석 흐름을 사용한다.

## 실행 경로

```bash
python3 $AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/main.py <url>
python3 $AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/fetch_thread.py <tweet_url>
```

Node 기반 Defuddle 추출 의존성 설치(필요 시):

```bash
npm --prefix $AGENT_COMMON_FILES_DIR/skills/web-fetch install
```

`python3`가 없는 Windows 환경에서는 `python`을 쓴다.

## 노드별 제약

- 데이터센터 IP 노드: 유튜브가 봇으로 차단해 `yt-dlp`와 `main.py`가 실패할 수 있다. 가정용 회선 노드에서 받는다.
- 로그인 쿠키를 붙여 유튜브 차단을 우회하지 않는다.

## 공유 모듈과 진입점

공유 패키지 정본은 `$AGENT_COMMON_FILES_DIR/lib/web/`이며, 스킬 전용 진입점은 아래와 같다.
- `$AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/main.py`
- `$AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/fetch_thread.py`
- `$AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/twitter/`
- `$AGENT_COMMON_FILES_DIR/skills/web-fetch/scripts/defuddle_runner.mjs`

## Twitter/X 추출

공식 X API를 1순위로 쓰되, 실패하거나 `search/recent` 범위 밖 타래 복원이 부족하면 아래 fallback을 순차 적용한다(기존 fallback 제거 금지).

1. 공식 X API (단일 트윗 + 최근 same-author thread 검색)
2. FxTwitter API (단일 트윗 + replies 수 감지)
3. ThreadReaderApp (인덱싱된 타래 추출)
4. Nitter (HTML fallback)
5. Playwright (`x.com` 직접 접근 최후 fallback)

- 인증: 비밀 저장소의 X API Bearer 토큰을 쓴다. Bearer Token 조회 실패 시 종료하지 않고 fallback으로 진행한다.

## 사용 원칙

- URL 콘텐츠 조회 시 일반 웹 fetch보다 이 스킬을 우선한다.
- 스모크 테스트는 `--help`와 로컬 HTML 표준 입력 Defuddle dry smoke처럼 외부 API 실호출 없이 수행한다.
- 캐시는 scratch `.local/cache/web`, Twitter/X 미디어 다운로드는 scratch `.local/tmp/slack_files`에 저장한다.
- 배포, 서비스 재시작, `agents.yaml` 수정은 이 스킬의 범위가 아니다.

