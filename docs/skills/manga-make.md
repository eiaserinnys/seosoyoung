---
title: manga-make
description: '각본과 네임(콘티)을 쓰고, 글자 없는 흑백 펜선 컷을 Higgsfield(무료 대안 Codex)로 한 장씩 그린 뒤, 컷
  배치와 말풍선과 대사를 코드로 얹어 AI 티가 덜한 만화를 만든다. "만화 그려줘", "4컷 만화로 만들어", 말풍선과 대사가 있는 한 페이지
  이상의 만화를 요청받으면 사용한다. 말풍선 없는 일러스트 한 장은 gpt-image-gen이나 higgsfield-generate다.

  '
tags:
- skill
- common-skill
- manga-make
- skill-body
source_path: skills/manga-make
id: pub_4c456b7dd11f
category: skill
subcategory: common
updated_at: '2026-12-10T11:14:01.225Z'
---

# manga-make

AI 느낌이 덜한 만화(4컷, 단편 페이지)를 제작하는 절차다. 각본과 콘티(네임)를 작성하고, 글자 없는 컷 이미지를 한 장씩 그린 뒤, 컷 배치와 말풍선과 대사는 코드로 조판한다(페이지 통째 생성은 컷 어긋남과 한글 깨짐을 유발하므로 금지). 컷 경계를 넘는 큰 인물은 그림 생성으로 그리지 않고, 배경을 뺀 인물 그림을 조판에서 `overlays`로 칸 위에 얹는다.

스크립트 경로: `$AGENT_COMMON_FILES_DIR/skills/manga-make/scripts/` (새 네임은 `examples/name-example.yaml` 복사).

| 스크립트 | 역할 |
|---|---|
| `hf_image.py` | Higgsfield에서 컷 1장 생성(크레딧 사전 계산 및 상한 초과 차단). 정본을 넣어 Nano Banana Pro나 GPT Image 2.6으로 그릴 때 쓴다. 기본인 sunburst 경로는 gpt-image-gen의 `generate.py`다(5절) |
| `codex_image.py` | Codex 구독 내장 이미지 생성으로 컷 1장 생성. 무료 대안 |
| `compose.py` | `name.yaml` 기반 페이지와 컷별 낱장 조판(`--placeholders` 콘티 시안, 규칙 위반 경고). 말풍선 그리기는 같은 폴더의 `bubbles.py` |
| `tone.py` | 매끈한 회색 비율 측정(`measure`), 흑백 망점 원고 변환(`screen`) |

## 0. 기본 조건과 작업 폴더

명시되지 않은 항목은 아래 기본값으로 바로 시작한다.

| 항목 | 기본값 |
|---|---|
| 길이 | 1페이지, 4~6컷 (4컷 만화는 `yonkoma`) |
| 언어와 방향 | 한국어 가로쓰기 `reading: ltr` (일본식 `rtl`은 요청 시) |
| 화풍 | 만화마다 미드저니 스타일 코드(4절). 요청에 화풍이 없으면 후보 코드로 같은 시험 컷을 그려 보이고 정한다 |
| 그림 경로 | 인물마다 만화 정본 한 장을 고정하고 그 한 장을 넣어 컷을 한 장씩 그린다(4절). 미드저니를 못 쓰면 화풍 명세서와 GPT Image 2.6 |
| 페이지 크기 | `1600x2263` (A4 비율) |

작업 폴더: `$SCRATCH_WORKSPACE_DIR/.local/artifacts/manga/<slug>/` (`name.yaml`, `chars/`, `prompts/`, `panels/`, `out/`). `cd`하지 않고 절대 경로로 실행한다.

```bash
W="$SCRATCH_WORKSPACE_DIR/.local/artifacts/manga/<slug>"
M="$AGENT_COMMON_FILES_DIR/skills/manga-make/scripts"
```

## 1. 각본

- 기승전결과 마지막 컷의 웃음/여운을 먼저 정한다. 페이지 끝 컷은 넘김 걸림(히키), 다음 페이지 첫 컷은 답(메쿠리)으로 설계한다.
- 컷당 보이는 동작 1개. 감정은 카메라 지시 대신 사물과 몸의 구체적 상태로 적는다.
- 말풍선 1개당 한국어 25자 안팎(40자 초과 시 분할), 컷당 말풍선 3개 이하. 원작 대사가 있으면 고치지 않는다.

## 2. 네임 쓰기

`name.yaml` 구조: `meta`(제목, `reading`, `canvas`, `margin`, `gutter`, `border`, `fonts`), `cast`(키, 표시 이름), `pages`(`layout`, `panels`, `overlays`, 쪽별 `canvas`, `margin`, `border`). 컷 필드: `id`, `shot`, `cast`, `bg`, `action`, `image`(`panels/<id>.png`), `focus`, `zoom`, `faces`, `bubbles`(직접 분할 시만 `rect`). 말풍선 필드: `type`, `speaker`, `text`, `at`, `width`, `extent`, `tail`, `size`, `angle`. `at`, `tail`, `faces`, `focus`, `extent`는 컷 내 `%` 좌표다.

- `layout` 프리셋: `std6`(기본), `rally6`, `grid4`, `bigbottom4`, `stack3`, `yonkoma`, `full`. 인접 페이지는 다른 프리셋을 쓴다.
- `bg`(배경 밀도): `0`(배경 없음, 효과만: 감정 정점/결정 대사), `1`(장소 요소 1~2개: 기본 대화), `2`(상세 배경: 장소 제시). 한 페이지에 0, 1, 2를 섞고 `2`는 2컷 이하. `bg: 1`의 `action`에는 색이 아니라 구체적 요소 이름을 적는다.
- 결정 대사와 감정 정점은 얼굴 클로즈업 큰 컷에 배치한다.
- 이웃한 컷은 샷 크기와 앵글을 바꾼다. 정면 미디엄 샷이 이어지면 구도가 되풀이되어 밋밋하다.
- 말풍선 `type`: `speech`(일반), `thought`(속마음, 원 3개), `shout`(외침, 페이지당 최대 1개), `whisper`(점선), `box`(독백/회상), `caption`(내레이션, 꼬리 없음), `sfx`(외곽선 효과음).
- 말풍선은 화자가 보는 쪽 얼굴 앞에 둔다(뒤통수 쪽 금지). 화면 밖 목소리는 `tail`을 생략한다.
- 글꼴: `meta.fonts`의 `dialogue`, `narration`, `sfx`에 fc-match 패턴이나 글꼴 파일 경로(`.ttf`, `.otf`, `.ttc`, `name.yaml` 기준 상대 경로)를 쓴다. 시스템에 설치되지 않은 글꼴(몽돌 등)은 파일 경로로 적는다. 패턴이 다른 글꼴로 대체되면 「글꼴 대체」 경고가 난다.
- 글자 크기와 선 굵기는 `meta.canvas` 폭을 기준으로 정해지므로 쪽별 `canvas`를 바꿔도 모든 쪽에서 같다.
- 빈 말풍선(말하는 기색만 낼 때): `text` 없이 `extent: [폭%, 높이%]`를 준다. `extent`를 주면 글이 있어도 그 크기로 그리고, 글이 넘치면 경고가 난다.
- 칸 밖 큰 인물: 쪽의 `overlays`에 `{image: 배경을 뺀 투명 PNG, rect: [x, y, w, h](쪽 px), halo: 흰 테두리 px, label, bubbles}`를 둔다. 그림은 `rect` 안에 가로 가운데, 바닥 맞춤으로 컷과 테두리 위에 얹히고, 그 말풍선(`at`, `tail`은 `rect` 안 %)은 맨 위에 그려진다. 배경 빼기는 rembg `isnet-anime` 등으로 한다.

```link
pick: catalog
axis: [camera.shot-size, camera.angle]
note: 컷마다 shot을 정할 때
```

## 3. 콘티 시안

```bash
python3 "$M/compose.py" "$W/name.yaml" --out-dir "$W/out/conti" --placeholders
python3 "$M/compose.py" "$W/name.yaml" --plan
```

- `$W/out/conti/report.json` 경고를 0으로 만든 뒤 사용자에게 콘티를 확인받는다(카드 작업 시 콘티 첨부).
- 두 인물이 몸으로 얽히는 핵심 컷은 거친 흑백 러프 2~3안(`rough pencil storyboard sketch, simple figures, no shading`, `--quality low`)을 먼저 그려 구도를 확정한다.
- `--plan`이 출력하는 컷별 비율(`1:1`~`21:9`)을 프롬프트와 `--aspect`에 그대로 쓴다. 가로세로 비가 3을 넘는 띠 컷은 인물과 얼굴을 세로 중앙 띠에 배치하도록 프롬프트에 명시하고 조판에서 `focus`로 맞춘다.

## 4. 화풍과 인물 정본

콘티를 확인받은 뒤 화풍을 정하고 인물마다 만화 정본 한 장을 고정한다. 결과물은 `$W/style/mj.txt`(명세서 경로는 `$W/style/spec.txt`와 기준 그림)와 인물별 `$W/refs/<키>-canon.png`이며, 사용자가 정본과 인물 시트를 확인하기 전에는 5절로 넘어가지 않는다.

```link
call: manga-style-canon
when: 콘티를 확인받은 뒤 화풍과 인물 정본을 정할 때, 정본에서 설정과 다른 곳을 고칠 때
```

## 5. 컷 그림

### 그림 경로 고르기

- **기본 (정본과 `gpt-image-2.6-sunburst`, gpt-image-gen의 `generate.py --input-image`)**: 4절에서 확정한 정본을 입력 그림으로 넣어 컷을 한 장씩 그린다. 구도와 표정 지시, 콘티 낙서나 연필 러프나 펜선 같은 작화 단계 지시를 따른다. 정본을 지키는지는 컷마다 확인한다(아래 「생성과 망점 정규화」 2번). 장당 어림 비용은 quality high, 정본 한 장 입력에서 1536x1024와 1792x1024 약 0.05달러, 1536x2304 약 0.08달러, 2048x2048 약 0.12달러다. OpenAI 과금이라 Higgsfield 크레딧과 따로 달러로 센다.
- **정본과 Nano Banana Pro (`hf_image.py --model nano_banana_pro --resolution 2k`)**: 같은 정본을 앞 참조로 넣는다. 장당 2크레딧(약 0.09달러)이다.
- **GPT Image 2.6 (`hf_image.py`, 모델 인자 생략)**: 같은 참조 구성으로 장당 1.25크레딧(약 0.05달러), `--resolution 2k`는 2크레딧이다. 미드저니를 못 써 화풍 명세서와 기준 그림으로 갈 때의 기본이다. 배경 화풍을 따로 맞추려면 카탈로그 그리드에서 배경이 보이는 칸 하나를 마지막 참조로 넣는다.
- Nano Banana 2(`--model nano_banana_flash`)는 테두리, 종이 질감, 말풍선 여백 침범 문제로 쓰지 않는다.
- Higgsfield CLI는 hub-node 신뢰 프리셋 세션 전용이다. 타 노드나 샌드박스 세션이면 hub-node 신뢰 프리셋 세션에 위임한다.
- 비용 계산: 1크레딧 = 0.043달러. 작업 총 예상치(재시도 포함)가 24크레딧(약 1달러) 이상이면 그리기 전 확인받는다(`paid-api-cost.md`).
- **무료 대안 (`codex_image.py`)**: `list_node_model_presets(node_id, preset_ids: ["codex-terra"])`에서 `weekly_headroom.remaining_percent > window_remaining_percent`일 때만 사용한다.

```link
call: higgsfield-generate
when: Higgsfield 로그인이 풀렸거나, 남은 크레딧과 실제로 쓴 크레딧을 확인하거나, GPT Image 2.6과 Nano Banana Pro 밖의 모델을 쓸 때
```



### 컷 프롬프트 파일 (`prompts/<id>.txt`, 영어)

1. `TASK: Draw ONE finished monochrome manga panel, aspect <--plan의 비율>.` (컬러 화풍이면 `monochrome` 자리에 `in soft muted flat colors`처럼 화풍의 색을 적는다)
2. 참조 역할: `Image 1 is the art-style anchor. Match its face construction, eye, nose and mouth shapes, proportions, line weight, black masses and shading. Do not copy its layout or poses.` 다음 Image부터 그 컷 등장인물 시트(`copy only face, hair and outfit ... Do not copy their poses, framing or any text.`). `--ref`는 최대 4장. 정본 원화 경로에서는 인물마다 `Image N is the character design and art-style anchor for <이름>. Copy her face, hair, accessories and outfit exactly, and match its line weight, colors and face construction. Do not copy its pose or framing.`을 쓰고, 마지막 참조에 `Image N is an art style reference only, for the background drawing and color treatment. Do not copy its character, pose or clothing.`을 둔다. 두 인물이 나오는 컷은 장신구가 옮겨 가지 않게 `Each keeps her own accessories`를 SCENE에 적는다.
3. `SCENE:` 보이는 동작, 인물별 이름/외형 요약/몸짓/시선, 있는 것과 없는 것.
4. `CAMERA:` 샷 이름.
5. `BACKGROUND:` `bg 0`은 `No background objects; plain white with a few speed lines or a light dot tone.`, `bg 1`은 요소 1~2개 이름, `bg 2`는 상세 배경.
6. 화풍 명세서(`$W/style/spec.txt`) 그대로. 명세서가 없는 정본 원화 경로와 빠른 시험에서는 아래 기본 블록. 콘티 낙서, 연필 러프, 펜선처럼 덜 그려진 단계를 보이는 컷은 이 자리에 그 단계의 재료와 없어야 할 것(먹, 톤, 얼굴 등)을 적는다.
7. `COMPOSITION: Keep the <위치> area calm and almost empty white for a speech balloon added later.` (네임의 `at` 기준).
8. `OUTPUT: No text, no letters, no numbers, no speech bubbles, no captions, no logos, no panel borders.`

화가, 작품, 출판사 이름은 쓰지 않고 기법 용어로 대체한다.

### 흑백 펜선 기본 블록 (명세서가 없을 때와 정본 원화 경로)

```text
STYLE: Japanese manga manuscript drawn by hand with a G-pen on white paper. Outer contours slightly bold, inner details thin, natural pressure taper at stroke ends. Solid black (beta) only on hair masses and the darkest folds. Shadows only where needed, as halftone dot screentone in at most two densities (about 10% and 20%). Pure white, pure black and dot screen only. Draw every line, hatching stroke and screentone cleanly: confident smooth contours, tidy parallel hatching in one direction, crisp evenly spaced dots. Group hair into readable masses; draw only the folds that explain the pose. In close-ups, drop the background and leave white space.
AVOID: no muddy grey, no noise, no smudges, no scratchy double lines, no grey airbrush gradients, no gloss, no reflected light, no rim light, no light rays, no photoreal texture, no dense hair strands, no decorative hatching everywhere, no 3D render look.
```

컬러 만화일 때는 `STYLE` 첫 두 문장을 `Japanese manga panel with clean ink line art and flat cel colors, few colors, no gradients.`로 바꾸고 `AVOID`는 유지한다.

### 생성과 망점 정규화

1. 시험 컷 2장(대화 컷 1 + 감정 클로즈업 1)으로 화풍과 인물을 먼저 검증한다.
2. 통과 후 나머지를 포그라운드로 1장씩 순차로 그린다(백그라운드 금지, Bash `timeout: 600000`). 한 장을 그릴 때마다 열어 정본과 얼굴, 머리 묶는 높이, 장신구 개수와 모양, 선과 톤을 견주고, 어긋나면 다음 컷으로 넘어가지 않고 그 컷을 다시 그린다. 여러 컷을 한 번에 돌린 뒤 몰아서 보지 않는다.

```bash
# 기본: 정본과 sunburst
python3 "$AGENT_COMMON_FILES_DIR/skills/gpt-image-gen/scripts/generate.py" --model gpt-image-2.6-sunburst \
  --input-image "$W/refs/a-canon.png" --prompt "$(cat "$W/prompts/1-1.txt")" \
  --size 1536x1024 --quality high --output "$W/panels/1-1.png"
# 정본과 Nano Banana Pro
python3 "$M/hf_image.py" --prompt-file "$W/prompts/1-1.txt" --out "$W/panels/1-1.png" \
  --aspect 16:9 --model nano_banana_pro --resolution 2k --ref "$W/refs/a-canon.png"
```

- sunburst 경로의 크기는 `1024x1024`, `1536x1024`, `1024x1536`, `1792x1024`, `1536x2304`, `2048x2048` 가운데 컷 비율에 가까운 것을 고른다. `generate.py`는 쓴 토큰을 알려 주지 않으므로 위 장당 비용을 어림값으로 삼아 누적을 센다.

- 성공 시 출력 JSON의 크레딧을 누적 집계한다. 종료 코드: `4`(`--max-credits` 기본 3 초과로 미실행), `3`(생성 실패, 1회 재시도), `124`(시간 초과).
- Codex 대안은 `codex_image.py`에 동일 인자 + `--keep-takes --timeout 300`(비율은 프롬프트 1번 줄로 지정).
3. 흑백 만화는 컷마다 `python3 "$M/tone.py" measure "$W/panels/<id>.png" --max-smooth-gray 0.03` 실행(평면 채색 컬러 화풍은 칠한 면이 매끈한 회색으로 잡히므로 건너뛰고 7절 눈 검수로 본다). 초과 시 재생성하거나 원본을 `panels/<id>.raw.png`로 옮긴 뒤 `python3 "$M/tone.py" screen "$W/panels/<id>.raw.png" "$W/panels/<id>.png"`로 망점 변환한다.
   - 1컷이라도 망점 변환하면 질감 통일을 위해 해당 페이지 전체 컷을 변환한다.
   - 짙은 회색 옷이 머리와 뭉치면 `--ink 0.15`처럼 먹 임계값을 낮춘다.

## 6. 조판

1. 컷 이미지를 직접 열어 `faces`(얼굴 상자, %)와 말풍선 `at`, `tail`을 맞춘다. `tail`은 화자의 입 쪽을 가리키는 점이다. 꼬리는 말풍선 가장자리에서 그 방향으로 글자 2.2자(외침은 톱니 끝에서 2.2자)까지만 그려지므로, 말풍선을 화자 얼굴 가까이 두어 짧은 꼬리가 입을 가리키게 한다. 꼬리 끝을 얼굴 안으로 넣지 않는다. 말풍선이 얼굴을 가리면 그림 재생성 대신 말풍선을 이동한다.
2. 인물 가장자리 잘림은 `focus`와 `zoom`으로 보정한다.
3. 아래 명령의 경고가 0이 될 때까지 수정한다(겹침 검사에 꼬리 끝 포함).

```bash
python3 "$M/compose.py" "$W/name.yaml" --out-dir "$W/out/final" --review --strict
```

4. 컷별 낱장(SNS에 한 장씩 올릴 때)은 컷마다 `layout: full` 쪽 하나를 둔 네임(`name-cuts.yaml`)을 따로 쓴다. `meta.canvas`는 글자 기준 판형(예: `[1920, 1080]`), `meta.margin: 0`, `meta.border`로 모든 장의 테두리 두께를 같게 하고, 쪽마다 `canvas`로 판형을 달리한다. 위 명령에 `--out-dir "$W/out/cuts"`로 내면 `page-NN.png`가 컷 순서다.

## 7. 검수와 산출

최종 페이지를 원본 크기와 모바일 폭으로 모두 열어 보고 `out/final/review.png`로 얼굴 일관성을 점검한다.

- 읽는 순서와 말풍선 꼬리 화자 일치, 인물 얼굴/머리/옷/소품 일관성, 손가락/팔/소품 정확성.
- 컷마다 얼굴 짜임, 눈, 선 굵기, 그림자 방식이 정한 화풍(스타일 코드의 시험 격자나 기준 그림)과 같다. 벗어난 컷은 다시 그린다(GPT Image 경로는 기준 그림을 Image 1로 다시 넣는다).
- 그림 생성이 그려 넣은 글자, 숫자, 컷 번호, 말풍선 없음(발견 시 덮지 말고 재생성). 조판의 `extent` 빈 말풍선은 해당하지 않는다.
- 페이지 내 `bg` 밀도 혼재, 광택/에어브러시 회색/빛줄기 없음.
- 무효 지시(「画力1」, 「へたうま」, 선 떨림)와 펜선을 코드로 다시 긋는 후처리 금지.
- 컷당 재생성 상한 2회(초과 시 잔여 결함 보고). 재시도는 지시 추가보다 동일 프롬프트 재호출 우선. 부분 수정은 해당 컷을 첫 참조로 넣고 `Edit: change only <고칠 것>. Keep everything else identical.` 사용.
- 최종 산출물: `out/final/page-NN.png` (카드 증거 첨부 + 총 사용 크레딧 보고). `name.yaml`, 시트, 프롬프트, 컷 원본은 대사 수정/번역 재조판을 위해 보존한다.
