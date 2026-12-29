---
title: slideshow-make
description: 'slides 서비스에 슬라이드 덱을 MCP 도구로 꾸리고, 캡처로 배치를 확인하고, 디렉터가 장에 남긴 커멘트를 판 번호에
  맞춰 반영하는 절차. "슬라이드 만들어줘", "발표 자료 만들어줘", "덱 커멘트 반영" 요청이나 slides 덱을 만들고 고칠 때 반드시 사용한다.
  HTML 문서와 발행 페이지는 html-make, 16:9 HTML 모션 슬라이드는 motion-graphics다.

  '
tags:
- skill
- common-skill
- slideshow-make
- skill-body
source_path: skills/slideshow-make
id: pub_9aa2afcb41a1
category: skill
subcategory: common
updated_at: '2026-12-28T16:31:54.047Z'
---

# slideshow-make

slides 서비스(`<SLIDES_URL>`)에 JSON 슬라이드 덱을 만들고 고치는 절차다. 문구는 디렉터가 화면에서 직접 고치고 그림이나 구성 등 에이전트 작업은 장 커멘트로 남기므로, 디렉터가 고친 글을 덮지 않는 순서를 지킨다.

## 시작하기 전에

- 도구 17개는 세션에 `mcp__Slides__<이름>`으로 보인다(아래는 뒤 이름만 표기). 도구가 없으면 토큰이나 설정을 찾지 말고 부른 세션에 알리고 멈춘다.
- 스크립트는 `prep_image.py`(그림 축소)와 `deck_shots.py`(덱 캡처) 둘이며 Vault/토큰을 읽지 않는다.
- 덱은 `html-publish`(pages)에 올리지 않고 slides 커멘트로 검토받는다.
- 로컬 작업물(원본/축소 그림, 캡처)은 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/slides/<슬러그>/`에 둔다.

## 1. 받는다

- 개요, 슬러그(소문자/숫자/하이픈 3~64자, 주소 `<SLIDES_URL>/<슬러그>`, 미지정 시 제목에서 짓고 검토 요청에 기재), 테마(기본 `light`)를 받는다.
- `list_decks`로 기존 덱이 있는지 확인하고 있으면 새로 만들지 않고 9단계 순서로 고친다.

## 2. 구성한다

`describe_format`을 먼저 불러 유형별 쓰임(`use`), 칸 목록, 한도(`max`, `lines`, `min`), 공통 칸(`common`), 목록 수용 기준(`fits`), 테마 색(`tokens`)을 정본으로 읽는다(기억이나 옛 덱으로 칸을 짐작하지 않는다).

장마다 「하는 말 한 문장」을 먼저 쓰고 무대에 맞는 유형을 고른다(`use`가 우선):

| 무대 | 유형 |
|---|---|
| 그림 한 장(기본형) | `scene` |
| 비교 2~4개 | `columns` |
| 사례 그림 여러 장 | `gallery` |
| 구조, 흐름, 숫자 | `figure` |
| 설명 항목 | `points` |
| 한 마디 | `statement` |
| 인용/일화 | `quote` |

- 첫 장은 표지(덱 정보에서 자동 반영하므로 제목/부제/분류/발표자/날짜를 장에 중복 기재 금지). 차례 장은 구분 장 제목을 모으므로 섹션마다 구분 장을 둔다.
- 한 장 한 메시지 원칙. 재생기는 넘침을 축소하지 않고 넘침으로 알리므로 한도를 넘으면 줄이거나 장을 나눈다.
- 목록 칸은 `fits`에서 해당 조합(`with`) 행을 찾아 한도까지 쓰면 `guaranteed` 이하, 짧게 써도 `oneLine` 이하로 맞춘다.
- 공통 칸(`caption`, `credit`, `notes`, `hidden`)은 해당 유형의 `common`에 허용된 것만 쓴다(표지는 `caption`/`credit` 불가).
- slides 서비스 덱이 아니라 16:9 단일 HTML 모션 슬라이드나 MP4 모션 그래픽 발표물이 필요하면 `motion-graphics`를 호출한다. PT 구성에서 모션 슬라이드 스타일, 시각 은유, 장면 전환 패턴을 참고할 때는 아래 모션 슬라이드 카탈로그를 펼친다.

```link
call: motion-graphics
when: slides 서비스 덱 대신 16:9 단일 HTML 모션 슬라이드나 MP4 모션 그래픽 발표물을 만들 때
```

```link
pick: catalog
axis: [motion.slides]
optional: true
note: PT 제작에서 모션 슬라이드 스타일과 장면 연출 패턴을 참고할 때만
```

## 3. 글을 쓴다

- 자막은 두 줄 이내(권장 12~35자 한 줄; 줄바꿈을 직접 적으면 그대로 따르며 3줄 이상은 6단계 넘침에 잡힘).
- 꾸밈은 `**강조**`(한 장 최대 3곳)와 줄바꿈만 지원(HTML/링크 문법 미해석, 주소는 `url` 칸, `line` 칸 줄바꿈 금지).
- `notes`는 덱 공개 시 함께 노출되므로 내부 카드 번호, 비밀값, 이메일, 작업 메모를 적지 않는다.
- 초안 작성 후 아래 스킬의 **1패스(지문 린트와 금지 표현 대조)만** 돌린다(2~3패스 생략).

```link
call: sentence-gate
when: 자막과 노트 초안을 다 썼을 때
note: 1패스만 돈다
```

## 4. 삽화를 고른다

앞 단계로 해결되면 뒤로 가지 않는다:
1. 실제 자료(화면 캡처, 책 표지, 인물 사진, 논문 도표) 확보.
2. 분위기 사진은 무료 라이선스(Openverse, Wikimedia Commons 등) 후보 비교 후 선정(작가/라이선스 기록).
3. 구조, 흐름, 숫자는 덱 테마 색에 맞춘 SVG 도식 제작.
4. 위 셋으로 불가할 때만 생성 이미지 사용(장수와 예상 비용 사전 보고, 1달러 이상 확인 필수, `paid-api-cost.md`).

## 4.1 도식을 그린다

```link
call: diagram-autolayout
when: 흐름도, 시퀀스, ER, 막대나 선이나 도넛 차트를 그릴 때
```

```link
call: stack-diagram
when: 기술 스택이나 시스템 구성도를 로고와 함께 그릴 때
```

```link
call: statechart
when: 상태와 전이 규칙을 스테이트차트로 그릴 때
```

- 테마 색은 `describe_format` 테마 `tokens`(`bg`, `ink`, `ink-2`, `rule`, `accent`) 값을 직접 적는다(외부 이미지 SVG는 덱 CSS 변수/웹폰트 미상속). 6단계 캡처에서 글꼴과 오탈자를 확인한다.
- 아래 표에서 `flow`/`sequence`/`er`/`chart`/`stack-diagram` 행은 위 스킬로, 「프리셋 HTML」/「프리셋 컴포넌트」 행은 SVG 그림 파일로 그려 올린다(사진/코드 행은 덱 미사용).

```link
include: info-shape
section: "고르는 표"
note: 표만 펼친다. 카탈로그의 고르는 규칙은 HTML 문서용이라 가져오지 않는다
```

## 4.2 생성 이미지를 만든다

4단계 4순위일 때만 장수와 예상 비용을 먼저 보고한 뒤 호출한다.





```link
call: generate-chibi-seosoyoung
when: 치비 서소영이 나오는 삽화를 넣을 때
```

## 4.3 그림을 장에 적는다

- 그림 칸에는 업로드 응답 `name` 문자열 또는 `{ src, fit, focus, alt }` 객체를 적는다.
- `scene`은 아래쪽 가운데(높이 192px, 가로 1280px)를 자막 상자가 덮으므로 얼굴과 글자가 피하도록 `focus`(예: `"50% 40%"`)를 맞춘다. 화면 캡처와 세로 그림은 `fit: "contain"`을 쓴다.
- `alt` 생략 시 자막이 대체한다. 화면 출처 한 줄은 `credit`, 추적 기록은 업로드 시 `source`에 남긴다.

```json
{
  "type": "scene",
  "image": { "src": "toast.jpg", "focus": "50% 40%", "alt": "긴 탁자 양쪽에서 잔을 든 사람들" },
  "caption": "좋은 팀은 **같은 탁자**에 앉는다",
  "credit": "사진: Jane Doe, CC BY 4.0",
  "notes": "이 장에서 풀어 말할 내용"
}
```

## 5. 덱을 꾸린다

1. `create_deck(slug, info)`(`title`, `theme` 필수; `subtitle`, `kind`, `author`, `date` 선택; 기본 비공개, `rev`와 주소 반환; `slug_taken`은 보관 덱 포함 중복).
2. 이미지 긴 변 1920px 이하 축소:
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/slideshow-make/scripts/prep_image.py" <입력 파일> [...] --out-dir <폴더> [--max-edge 1920]
   ```
   줄별 JSON(`src`, `out`, `width`, `height`, `bytes`, `content_type`) 출력.
3. 그림마다 `create_image_upload(slug, filename, content_type, source)` 호출 후 `curl -fsS -T <out 파일> "<upload_url>"`로 업로드한다.
   - JPEG, PNG, WebP, GIF, SVG, 장당 10MB 한도. `source`에 `url`, `author`, `license`, 생성 이미지는 `prompt` 기재.
   - 장에는 반드시 응답의 `name`을 적는다. 업로드 URL은 10분 유효(`upload_invalid` 시 재발급)이며 서명 포함이므로 보고/카드에 옮기지 않는다. 덮어쓰기 불가(교체 시 새 업로드 후 이름 변경).
4. `add_slides(slug, base_rev, slides)`로 10장 안팎씩 나누어 추가한다(`id` 미기재, 응답 `rev`를 다음 `base_rev`로 연결, `invalid` 시 전체 거절이므로 `errors` 확인 후 재전송).

## 6. 배치를 확인한다

1. `get_preview_link(slug)`로 한시 주소(기본 60분, `minutes` 조정 가능)를 발급한다.
2. 캡처(무거운 명령: `hub-node`는 `heavy_verify.py` 러너):
   ```bash
   python3 "$AGENT_COMMON_FILES_DIR/skills/slideshow-make/scripts/deck_shots.py" --url "<미리보기 주소>" --out <폴더> --view present
   ```
   - `--view present`(1600x900, `slide-NN.png` + `contact-sheet.png`), `--view read`(폭 390), `--width N --height N`. 넘침은 `overflow.json`, 종료 코드 `0`(정상)/`2`(넘침)/`1`(실패).
3. `Read`로 `contact-sheet.png`와 그림 장을 직접 열어 얼굴/글자 잘림, 자막 줄바꿈 어색함, 자막 상자 가림, 그림-내용 정합을 확인한다.
4. `update_slides`로 수정 후 재촬영해 종료 코드 `0`과 시각 확인을 마치고 `--view read`도 1회 확인한다(`stale_base` 시 9단계 순서로 재조회).

## 7. 검토를 요청한다

- 첨부 3종: 덱 주소(`<SLIDES_URL>/<슬러그>`), `contact-sheet.png`, 판단이 갈린 장 목록. 카드 담당 세션은 `card-work`의 검수 요청 절차대로 `request_card_review` `report`에 주소/목록을, 확인 항목 증거에 모음 그림을 붙인다.
- 미리보기 주소는 붙이지 않는다(로그인 열람 시에만 연필/커멘트 노출).
- 비공개 유지가 기본이며 공개 요청 시에만 노트를 재검토한 뒤 `set_visibility(slug, private=false)`를 부른다.
- 검토 요청 뒤 지시 전까지 덱을 수정하지 않는다(디렉터 편집과 판 충돌 방지).

## 8. 디렉터가 본다

디렉터가 문구는 화면에서 직접 수정하고, 그림/구성/유형/테마 등 에이전트 작업은 장 커멘트로 남긴 뒤 카드로 「커멘트 반영」을 지시한다.

## 9. 커멘트를 반영한다

읽기와 쓰기를 한 판에 맞춰 디렉터 수정을 덮지 않는다.

1. `list_comments(slug)`로 열린 커멘트(`slide_id`, `page_no`) 조회.
2. `get_deck(slug)`로 최신 `rev`와 장 뼈대 조회.
3. `get_slides(slug, slide_ids, rev)`에 그 `rev`를 넘겨 현재 칸 값(디렉터 수정본 포함) 읽기.
4. 그림 교체는 4~5단계로 업로드(판 미생성).
5. `update_slides(slug, base_rev, changes)`에 같은 `rev`와 변경 대상(`slide_id`, `set`, `unset`)을 모아 한 판으로 반영한다.
   - **지시된 칸만 `set`에 넣고 장 전체를 되돌려 보내지 않는다.** 목록 칸(`items` 등)은 읽은 목록에서 해당 항목만 바꿔 전체 목록을 보낸다. 유형 변경은 `set.type`. 하나라도 오류면 전체 거절.
6. `stale_base` 거절 시 `latestRev`만 갈아 끼우지 말고 2번부터 다시 읽고 맞춘다(`changed`로 사이 변경 확인).
7. 6단계 캡처 확인 재실행.
8. 반영 커멘트마다 `resolve_comment(slug, comment_id, note, applied_rev)` 호출(`applied_rev`에 실제 수정 `rev` 명시). 미반영 커멘트는 열어 두고 보고에 사유를 적으며, 질문은 커멘트 대신 카드로 묻는다.

`move_slides`, `delete_slides`, `restore_revision`, `update_deck_info`도 같은 `base_rev` 규칙을 따른다.

## 디렉터의 수정을 덮지 않는 세 겹

1. 쓰기 직전 `get_deck`의 `rev`로 `get_slides`를 읽는다.
2. `base_rev` 불일치 시 번호만 바꾸지 않고 처음부터 재조회한다.
3. `update_slides`에는 지시된 칸만 보낸다(장 전체 덮어쓰기 금지).

