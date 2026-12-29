---
title: stack-diagram
description: '기술 스택, 시스템 구성도, 서비스 연결도를 공식 로고 타일과 묶음 상자, 글자를 피해 가는 직각 화살표로 그린다. JSON
  명세에 칸만 적으면 좌표와 선을 계산하고 충돌을 검사해 html-make 프리셋(Index, Apple, Astryx) 문서에 라이트, 다크,
  좁은 화면 목록까지 넣어 준다. 「아키텍처 다이어그램」, 「기술 스택 그림」, 「시스템 구성도」, 「로고로 구조 그려줘」 요청 시 사용한다. 로고
  없는 흐름도, 시퀀스, ER은 diagram-autolayout이다.

  '
tags:
- skill
- common-skill
- stack-diagram
- skill-body
source_path: skills/stack-diagram
id: pub_312d69d6409f
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.726Z'
---

# stack-diagram

기술 스택과 시스템 구성도를 공식 로고 타일, 묶음 상자, 직각 화살표로 그린다. JSON 명세에 노드, 묶음, 연결, 칸만 지정하면 스크립트가 좌표와 경로를 계산하고 선-글자 겹침을 검사한 뒤 넓은 화면 그림과 좁은 화면 목록을 함께 생성한다. 도식 선택은 `html-make`의 `info-shape`가 정한다.

## 대상과 경계

- **대상**: `html-make` Index, Apple, Astryx 문서의 기술 스택/시스템 구성도(서비스 배치, 기술 구성, 연결을 공식 로고로 표현).
- **비대상**: 로고 없는 흐름도/시퀀스/ER/차트(`diagram-autolayout`), 상세 패널 분기 탐색(`html-diagram`), 소울스트림 제품 화면.
- 페이지 틀과 색은 `html-make` 프리셋 토큰을 그대로 받는다.

## 자산

경로 기준: `$AGENT_COMMON_FILES_DIR/skills/stack-diagram/`.

| 파일 | 쓰임 |
|---|---|
| `scripts/fetch_icons.py` | 공식 로고 수집 및 `manifest.json` 생성 |
| `scripts/stack_build.py` | 명세 검사, 그림 조각 생성, 페이지 초안 주입 |
| `scripts/render_png.py` | 라이트/다크 PNG 렌더링 |
| `assets/stack-diagram.css`, `assets/stack-diagram.js`, `assets/preset-*.css` | 페이지 주입 스타일과 인터랙션 |
| `references/example.json` | 명세 견본 |

Python 3.9+ 표준 라이브러리로 실행(로고 수집 시 네트워크, PNG 렌더 시 Playwright+Chromium 필요).

## 절차

1. **내용 정의**: 기술 하나당 노드 하나(이름+짧은 역할), 같은 런타임/벤더/리포를 묶음(중첩 1단계 제한). 연결 3종: `primary`(주 요청/데이터 흐름), `internal`(보조 내부 연결), `dev`(CI/훅/배포, 점선).
2. **사실 확인**: 실제 시스템은 코드, 패키지 정의, 설정에서 확인한다. 공개 페이지에 호스트명, 포트, 내부 주소, IP를 넣지 않는다.
3. **로고 수집**: 아래 「로고」 절차로 아이콘 폴더 준비.
4. **명세 작성**: 아래 「명세」 절차. 한 화면에 안 읽히면 질문을 나눠 그림도 나눈다(`info-shape` 「고르는 규칙」).
5. **검사**:
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/stack-diagram/scripts/stack_build.py" check <명세.json> --icons <아이콘 폴더>
   ```
   묶음 충돌은 `grid.col_gaps`/`row_gaps`를 늘리고, 경로/라벨 자리 부족은 칸을 옮긴다. 경고(꺾임 5회+, 교차)는 그림을 보고 판단한다.
6. **페이지 주입**: `html-make` 초안에 `<!-- stack-diagram:<id> -->`와 `<!-- stack-diagram:credits -->`를 두고 실행한다.
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/stack-diagram/scripts/stack_build.py" page <초안.html> \
     --spec <a.json> --spec <b.json> --icons <아이콘 폴더> --out <결과.html>
   ```
   `<html>`의 `data-design`으로 프리셋 CSS/JS와 data URI 로고가 자동 주입되므로 초안에 CSS/JS를 옮기거나 base64 결과 파일을 직접 수정하지 않는다.
7. **시각 확인**: 라이트, 다크, 390px 좁은 폭 캡처(노드 무거운 작업 규칙 준수)로 선-글자/화살촉 겹침 없음, 두 테마 로고 가시성, 묶음 라벨 여백, 좁은 칸 목록 전환 및 가로 넘침 없음, 경로 단추 번호 순서를 확인한다.
8. **전달**: URL 공유는 `html-publish`, 이미지만 필요하면 PNG 렌더(HTML이 정본, 다른 도구로 다시 그리지 않음).



   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/stack-diagram/scripts/render_png.py" <결과.html> <출력.png> --scale 2
   ```
   라이트 `<출력>.png`와 다크 `<출력>-dark.png` 2장이 생성된다.

## 로고

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/stack-diagram/scripts/fetch_icons.py" <아이콘 폴더> \
  react fastify postgresql "tailwind:tailwindcss" "orpc=https://orpc.unnoq.com/logo.webp" "cron:lucide/clock" "s3:aws/s3"
```

| 형식 | 의미 |
|---|---|
| `name` / `name:slug` | 슬러그 지정(검색 순: svgl -> devicon -> gilbarbara/logos) |
| `name=URL` | 공식 로고 파일 URL 직접 지정 |
| `name:lucide/<icon>` | 브랜드 없는 개념 아이콘(사용자, 큐, 크론, 카드, 웹훅; 타일에 글자/이모지 금지) |
| `name:aws/<Name>` | AWS 공식 아이콘(`"tile": "bare"`, 패키지/파일 리포 커밋 금지) |

- **원본 색 유지**: 흰 로고는 재채색하지 않고 `"tile": "dark"`로 둔다(`manifest.json` `white_fill`은 추정이므로 SVG 직접 확인).
- **공식 마크만 사용**: `simple-icons`(단색 재작도) 금지. 모두 `FAIL`이면 프로젝트 리포(`logo*.svg`, `docs/`, `assets/`, `public/`)나 사이트(`/logo.svg`, `/favicon.svg`)에서 `name=URL`로 받는다.
- 벤더 하위 제품(Cloudflare D1/R2 등)은 벤더 로고+이름 구분. 묶음 라벨 아이콘(16px)은 정사각 마크 사용.
- 자체 바탕 사각형이 있는 단색 로고는 `"blend": true`(색 있는 로고 미사용). 큰 PNG 로고는 96px로 축소(data URI 무게 절감). 제3자 시스템 공개 페이지에서 상표 오인 방지.

## 명세

```json
{
  "id": "overview",
  "title": "전체 구조",
  "summary": "그림을 설명하는 한두 문장",
  "grid": {"cols": 5, "rows": 3, "col_pitch": 176, "row_pitch": 192,
           "col_gaps": {"1": 8}, "row_gaps": {"0": 24}, "width": 872},
  "legend": {"primary": "요청 경로", "dev": "배포"},
  "groups": [
    {"id": "core", "label": "중앙", "tone": "neutral", "members": ["api", "db"]}
  ],
  "nodes": [
    {"id": "api", "name": "API 서버", "role": "Fastify", "icon": "fastify", "col": 1, "row": 0,
     "tile": "light", "detail": "눌렀을 때 보이는 한두 문장"}
  ],
  "edges": [
    {"id": "e1", "from": "web", "to": "api", "kind": "primary", "label": "HTTPS", "both": false}
  ],
  "paths": [
    {"id": "request", "label": "요청 하나", "edges": ["e1", "e2"]}
  ]
}
```

- `col`/`row`는 칸 번호(좌표 직접 기재 금지), pitch/gap은 8의 배수(`col_gaps` 키는 해당 열 뒤 간격). 캔버스보다 좁으면 자동 목록 전환(`max_width` 기본 920).
- **페이지 폭 통일**: 한 페이지 그림들은 `grid.width`를 통일하고 표도 `.table-scroll{max-width:min(100%,872px)}`로 끝선을 맞춘다(Index 권장 `width: 872`, 5열 `col_pitch: 176` 또는 중첩 시 `168`+`col_gaps: 8`).
- `name`은 한 줄 160px 이내(한글 ~11자, 영문 ~20자; 144px 초과는 열 간격 168+ 필요), `role`은 144px(선택, 이름 반복 시 비움), `note`(선택 셋째 줄, 13px/144px, 높이 +18px이므로 필요 시 `row_gaps` 확대), 상세는 `detail`.
- 왕복은 선 2개(16px 간격, 양방향 한 줄은 `both`), 꺾이는 선은 끝 줄기 24px+ 확보. `from`/`to`에 묶음 id 사용 가능.
- `tone`: `neutral`, `accent`, `dashed`. `tile`: `light`, `dark`, `bare`. 묶음 `icon`은 전체 통일(전부 쓰거나 전부 생략).
- 묶음 라벨은 첫 열 상단을 막으므로 위에서 진입하는 선이 있으면 라벨을 한글 4자 이내로 줄이거나 아이콘 제거/둘째 열 이동. 한 노드에 선 5개 이상 몰리면 포트 4개로 합쳐지므로 노드 분산(동일 출발 분기는 허용).
- `label`은 한두 낱말(`html-make` 「시각적 직관성과 불필요한 텍스트 배제」 준수). `paths`는 중복 선 없이 순서대로 나열(번호 20px 사각형 자리 부족 시 gap +24). `legend`는 선 모양 구분이 요점일 때만 둔다.

## 프리셋별로 달라지는 것

정본은 `assets/preset-*.css`(페이지 덮어쓰기 금지). 치수와 글자 크기는 동일하고 색/모서리/글꼴/타일 색만 달라진다(Index 다크 타일 `#ECEDEA`). Index에서는 `.detail-content`에 그대로 두며 `diagram-autolayout`의 1.3배 고정과 가로 넘김은 쓰지 않는다.

## 하지 않는 것

- 좌표/선 수동 편집 금지(칸과 gap만 수정).
- 외부 공개 갤러리(`stacks.caru.moe`) 전송, 원본 자체 테마/모눈/Geist/JetBrains Mono/TSX 출력/AWS 전용 묶음 스타일 사용 금지.
- `fetch_icons.py` 수정은 업스트림 추적을 위해 최소화.

## 출처와 라이선스

- `caru-ini/stack-diagram`(commit `9e90a3b`) 기반(MIT, 공통 파일 `LICENSE`, `NOTICE.md`).
- 로고는 번들하지 않고 svgl, devicon(MIT), gilbarbara/logos(CC0), Lucide(ISC), AWS Architecture Icons, 각 브랜드 공식 파일에서 수집하며 `<!-- stack-diagram:credits -->`로 출처를 표기한다.

