---
title: monid
description: 'Monid CLI로 소셜(Reddit, X, YouTube, TikTok, Instagram) 게시물 검색, 프로필, 댓글,
  자막과 그 밖의 유료 데이터 도구를 키 하나로 부른다(무료판 우선, 영구 무료와 기간 한정 구분, 비용 경계). X 키워드 검색은 monid 무료판이
  막히거나 모자라면 서소영 계정(@seosoyoung_ai) X API 검색으로 넘어간다. "monid", "레딧/X/틱톡/유튜브에서 검색", "X에서
  키워드로 찾아줘", "소셜 반응 모아줘" 요청이나 키워드 기반 SNS 데이터가 필요할 때 사용한다. X status URL 한 건 읽기는 x-access,
  일반 URL 본문 추출은 web-fetch다.

  '
tags:
- skill
- common-skill
- monid
- social-search
- skill-body
source_path: skills/monid
id: pub_ac2908379fa4
category: skill
subcategory: common
updated_at: '2026-12-17T02:12:07.188Z'
---

# monid

Monid(monid.ai)는 수백 개 데이터 도구(소셜, 웹 검색과 수집, 회사와 인물 정보, 지도, 상품 가격, 생성 AI 등)를 키 하나와 선불 잔액 하나로 부르는 게이트웨이다. CLI `monid`로 discover, inspect, run 순서로 쓴다. 이 스킬은 노드 준비, 무료 범위, 비용 경계, 실행과 실패 처리를 정한다.

## 쓰는 자리와 경계

- 키워드로 소셜 게시물을 찾거나(Reddit, X, YouTube, TikTok, Instagram), 계정 프로필, 최근 게시물, 댓글, 자막을 구조화된 JSON으로 받을 때 쓴다. 무료 엔드포인트가 먼저다.
- X 키워드 검색은 monid 무료판을 먼저 쓰고, 막히거나 모자라면 아래 「X 검색 폴백 (서소영 계정)」으로 넘어간다.
- 이미 있는 도구가 하는 일은 그 도구로 한다. X status URL 한 건 읽기는 `x-access`, 일반 URL 본문 추출은 `web-fetch`, 일반 웹 검색은 기본 검색 도구를 쓴다.
- 그 밖의 데이터(회사와 인물 정보, 지도 리뷰, 상품 가격, 생성 AI)는 대부분 유료이므로 아래 「비용 경계」를 지킨다.

## 노드 준비 (노드마다 한 번)

1. `monid --version`으로 설치를 확인한다. 없으면 설치한다. 전역 npm 폴더에 쓸 권한이 없으면 사용자 폴더에 둔다(`$HOME/.local/bin`이 PATH에 있어야 한다). 무거운 명령 제한 규칙이 있는 노드는 그 규칙의 runner로 감싼다.

```bash
npm install -g --prefix "$HOME/.local" @monid-ai/cli@latest
```

2. `monid keys list`에 활성 키가 없으면 비밀 저장소의 Monid API 키를 읽어 `monid keys add -l main -k <키>`로 등록한다. 첫 키가 자동으로 활성 키가 되며 CLI 설정 파일에 저장된다.



3. `monid whoami`와 `monid balance`로 워크스페이스와 잔액을 확인한다.

- 에이전트 실행에서는 `NO_COLOR=1`을 붙인다. 명령 형식의 정본은 `monid <명령> --help`다.
- CLI 동봉 스킬(`monid skill get`)을 워크스페이스 스킬 폴더에 쓰지 않는다. 이 atom 스킬이 정본이다.

## 무료 범위

- `discover`, `inspect`, `tags`, `balance`, `runs` 조회는 무료다. `run`만 과금된다.
- 태그 뜻: `free`는 영구 무료이며 워크스페이스별 호출 제한이 붙는다. `promotion`은 기간 한정 할인이며 제한 글에 종료일이 적힌다. 기간 한정 여부는 이 태그로 가린다.
- 무료 소셜 도구(제공자 `sft`, 엔드포인트는 `/free/<플랫폼>/<기능>`):

| 플랫폼 | 기능 |
|---|---|
| Reddit | `search`, `post`, `comments`, `user`, `subreddit-posts` |
| X | `search`, `profile`, `replies`, `followers` |
| YouTube | `search`, `video`, `channel`, `channel-videos`, `comments`, `transcript` |
| TikTok | `search`, `video`, `videos`, `profile`, `comments`, `transcript` |
| Instagram | `profile`, `posts`, `reels`, `comments` |
| LinkedIn | `search` (이 도구만 하루 5회) |

- 제한: 소셜 도구 합산 시간당 50회, 하루 200회이고 `sft` 전체 합산 하루 300회다(워크스페이스 단위, 모든 노드가 같은 키를 쓰므로 함께 센다). 시간당 창은 첫 호출부터 1시간이며 남은 횟수는 응답 헤더 `RateLimit-Remaining`, `RateLimit-Reset`(초)에 있다.
- 공개 데이터만 받는다. 일치 없음, 비공개, 삭제 대상은 404다. 검색 결과는 최근 글 위주이고 한 번에 받는 개수가 작다(Reddit 검색 10개, X 검색 20개 등, `inspect`의 입력 스키마로 확인).
- 무료 웹 도구도 있다(제공자 `tinyfish`의 `/free/search`, `/free/fetch`). 목록과 제한은 바뀌므로 `monid discover -q "<필요한 것>" -t free`로 그때그때 확인한다.

## 실행

1. 찾기: `monid discover -q "<짧은 명사구>"`. 들여쓴 `└` 줄은 같은 엔드포인트의 무료나 할인판이다.
2. 확인: `monid inspect -p <제공자> -e <엔드포인트>`로 입력 스키마(`body`는 `-i`, `queryParams`는 `--query`, `pathParams`는 `--path`), Pricing, Offer(제한)를 읽는다. 입력을 짐작하지 않는다.
3. 실행: 결과는 작업 폴더의 `.local/tmp/` 아래에 저장한다. `-w`는 120초 이하로 주고, 시간이 넘으면 오류에 나온 run ID로 `monid runs get -r <runId> -w 120 -o <파일>`로 이어 받는다.

```bash
NO_COLOR=1 monid run -p sft -e /free/reddit/search -i '{"query":"<검색어>","limit":10}' -w 120 --save <run.json> -o <out.json>
```

4. 결과 확인: 상태 `COMPLETED`, Provider Response 2xx, 필요한 칸이 비지 않았는지 본다. 비었으면 데이터가 없다고 단정하지 않고 `discover` 결과 중 맞는 다른 엔드포인트를 시도한다(유료면 비용 경계 안에서).

## X 검색 폴백 (서소영 계정)

서소영 X 계정(@seosoyoung_ai)의 X API 자격증명으로 최근 7일 공개 글을 검색한다. monid를 거치지 않는다.

- 넘어가는 때: monid 무료 X 검색(`/free/x/search`)이 한도(429)에 걸렸을 때, 설치나 키 문제, 서비스 오류로 실패했을 때, 20개 넘게 필요하거나 최신순과 X 검색 연산자(`from:`, `lang:`, `-is:retweet` 등)가 꼭 필요할 때.
- 실행: 자격증명은 스크립트가 비밀 저장소에서 읽는다. 결과 꼴은 monid 무료 X 검색과 같다(`posts`의 `id`, `url`, `author`, `text`, `likes`, `comments`, `reposts`, `views`, `postedAt`). 다음 쪽 이어 받기용 `nextToken`도 함께 나온다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/monid/scripts/x_search.py" "<X 검색식>" --max-results 10 --ledger <장부.jsonl> -o <out.json>
```

- 상한: `--max-usd`(기본 1.0달러)와 `--ledger <경로>`(작업 단위 누적 장부 JSONL, 선택)를 쓴다. 호출 전에 `--max-results` x 0.005달러에 장부 누적을 더한 값이 상한을 넘으면 API 호출 없이 종료 코드 3으로 거절한다. 한 작업에서 여러 번 부를 때는 같은 장부 경로를 주어 누적으로 센다. 실행 뒤 표준 오류에 실제 받은 글 수 기준 `estimated_cost_usd=`가 나오고 장부에도 이 실제 추정 비용이 쌓이므로 보고에 적는다.
- 비용: 서소영 계정 X 개발자 앱의 종량제 크레딧에서 나간다. 받은 글 1건에 0.005달러다(X 공식 가격표, 같은 글은 하루 안에 다시 받아도 한 번만 센다). 작성자 정보의 과금 여부는 문서에 없으니 넉넉히 잡는다. `--max-results`(10~100)는 10으로 시작하고, 한 작업에서 여러 번 불러 누적 예상이 1달러에 닿으면 `paid-api-cost.md`대로 먼저 확인받는다. 같은 검색식을 다시 부르기 전에 저장한 결과 파일을 먼저 쓴다.
- 실패: 종료 코드 1이면 표준 오류의 status를 본다. 401과 403은 자격증명 문제로 보고 `x-post` 스킬의 인증 점검으로 확인한다. 429는 기다렸다가 다시 부른다. 종료 코드 3은 위 비용 상한 거절이며 API 호출은 일어나지 않았다.

## 비용 경계

- 무료 엔드포인트를 먼저 쓴다. 유료 `run` 전에는 `inspect`의 Pricing으로 예상 비용을 계산한다. 결과당 과금은 개수를 곱하고, 배열 입력(검색어, URL)은 한 요소씩, 개수 한도는 5~10으로 시작한다.
- 한 작업의 예상 비용이 1달러 이상이면 공통 규칙 `paid-api-cost.md`대로 실행 전에 확인받는다. CLI에는 비용 상한 옵션이 없고, REST API `POST /v1/run`의 `maxCost`(달러)는 예상 비용이 넘으면 실행을 거절한다. 잔액 자체가 쓸 수 있는 상한이다.
- 무료판이 제한(429 `RATE_LIMITED`)에 걸려도 monid 유료 정규판으로 저절로 옮기지 않는다. `Retry-After`만큼 기다리거나, 비용 경계 안에서만 옮긴다. X 검색은 「X 검색 폴백 (서소영 계정)」으로 넘어간다. `-w`나 `runs get` 중 429면 run은 이미 만들어졌으니 다시 실행하지 말고 이어 받는다.
- `monid topup`, 프로모 코드 사용, 결제 링크 생성은 디렉터 지시 없이 하지 않는다. 잔액 부족(402, `BLOCKED`)이면 필요한 금액과 함께 디렉터께 알린다.
- 유료 run을 썼으면 결과의 `cost`와 실행 뒤 `monid balance`를 보고에 적는다.
- `monid feedback`은 보내지 않는다. 입력이 맞았는데 쓸 수 없는 결과가 온 유료 run만 `monid dispute`로 환불을 요청할 수 있다.

## 실패 처리

- 명령 자체의 401: 키가 무효다. Vault 값으로 다시 등록해 보고, 그래도 실패하면 디렉터께 알린다. run 안의 Provider Response 401은 제공자 오류이며 키 문제가 아니다.
- `COMPLETED`인데 Provider Response 4xx/5xx: 과금되지 않는다. Output의 오류 본문을 읽고 입력을 `inspect`에 맞춰 고친다.
- 네트워크 오류로 `run` 결과를 못 받았으면 다시 실행하기 전에 `monid runs list`로 이미 만들어진 run이 있는지 본다(이중 과금 방지).
