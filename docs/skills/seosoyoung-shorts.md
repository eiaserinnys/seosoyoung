---
title: seosoyoung-shorts
description: '실사 서소영이 나와 설명하는 1분 세로 숏츠를 기획, 대본(앞 자르기와 이탈 지점 진단) 디렉터 확정, 레퍼런스와 컷 분할,
  Higgsfield Seedance나 MAGI-2 클립 생성과 검수, MAGI-2 2k 업스케일, 완성본 리테이크까지 디렉터 게이트 넷을 거쳐
  만든다. "숏츠 만들자", "서소영이 설명하는 1분 영상", 다이제스트나 기사를 숏츠로 옮기자는 요청에 사용한다. 대본은 shorts-script,
  편집(자막, 손글씨, 모션 그래픽, 음악)은 shorts-edit, 공개는 shorts-publish, 숏츠 스튜디오 앱의 발주는 shorts-studio-produce가
  맡는다.

  '
tags:
- skill
- common-skill
- seosoyoung-shorts
- skill-body
source_path: skills/seosoyoung-shorts
id: pub_91a1cf4a4912
category: skill
subcategory: common
updated_at: '2026-12-14T02:04:11.731Z'
---

# seosoyoung-shorts

실사 서소영(모던 서소영, PAS 일상복 포함)이 출연해 설명하는 1분 세로 숏츠를 기획부터 완성본까지 제작하고 공개 단계로 넘긴다.

흐름은 6단계이며 사이에 디렉터 게이트 4개를 둔다. 게이트를 건너뛰지 않는다. 숏츠 스튜디오 앱이 발주한 편은 게이트 2~4를 앱 화면에서 받으므로 그 카드 질문을 올리지 않고 숏츠 스튜디오 발주 스킬을 따른다.

1. 기획과 대본 (`shorts-script`) -> 게이트 1 대본 확정
2. 레퍼런스와 컷 분할 -> 게이트 2 비용 확인
3. 첫 클립 -> 게이트 3 첫 클립 확인
4. 나머지 클립
5. 편집과 업스케일 (`shorts-edit`) -> 게이트 4 완성본 검수와 리테이크
6. 3채널 공개 (`shorts-publish`)



## 0. 실행 조건

- 실행 노드는 Higgsfield에 로그인된 노드다. Higgsfield 로그인 자격이 홈에 있으므로 상자 밖 신뢰 프리셋 세션에서 생성한다(`higgsfield-generate` 1절).
- 카드 담당은 `seosoyoung`의 `gemini-neon`이고, Gemini 한도로 쓸 수 없으면 같은 에이전트의 `claude-opus`다(정본 서소영 `pas-role.md` 「카드 담당의 에이전트와 모델」). 둘 다 상자 밖 신뢰 프리셋이다.
- 작업 폴더는 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/c<카드번호>-<주제>-shorts/`다. 대본, 프롬프트, 레퍼런스, 클립, 편집 스크립트를 모두 여기에 둔다.
- 게이트 질문은 카드 질문으로 올리며 `card-work` 「카드 질문을 쓰는 법」을 따른다.

```link
call: card-work
when: 카드를 맡아 게이트 질문을 올리거나 항목 결과를 달 때
```

- 가장 최근 완성 편 작업 폴더(기준 틀: `$SCRATCH_WORKSPACE_DIR/.local/artifacts/c1954-loop-transformer-shorts/`)를 새 작업 폴더로 복사해 쓴다. 스크립트는 복사한 자리에서 `python3 -P`로 실행한다.

| 틀 폴더 파일 | 역할 |
|---|---|
| `prompts/global.txt` | 전역 프롬프트(레퍼런스 역할, 낙서 무시, 방과 빛, 연기 크기, 대사 규칙, 금지). 클립별 `c<N>_body.txt`를 붙여 `c<N>.txt` 구성 |
| `refs/pas-casual-front-doodle-heavy.png` | 얼굴 레퍼런스(Seedance 2.5용 낙서 판). 푼 머리는 `refs/modern-casual-front-doodle-heavy.png` |
| `faceless.py`, `make_board.py` | 의상 3면도 얼굴 회색 타원 마스킹, 게이트 2용 레퍼런스 판 생성 |
| `transcribe.py` | faster-whisper small 대사 및 단어 시각 받아쓰기 |
| `timeline.py`, `mg/` | 카드에서 직접 만드는 편의 조각 표와 자산 생성 틀. 이 편의 조립과 렌더는 `compose_c<번호>.py`가 tempest로 한다 (`shorts-edit`). 숏츠 스튜디오 발주 편은 쓰지 않고 `shorts-studio-produce` 「완성본 조립」의 `compose_spec.py`로 조립한다 |
| `pub/br.py` | 공유 브라우저 도우미 (`shorts-publish`) |

틀 폴더 밖 도구 위치(`$SCRATCH_WORKSPACE_DIR` 기준):
- 교차 받아쓰기 `oa_tr.py`, 음량 그래프 `envelope.py`: `.local/tmp/c1858/rev2/`
- AI 티 절감 장소 조사 `research_de_ai.md`, 낙서 생성 `make_doodle.py`: `.local/artifacts/c1951-riemann-shorts/`
- 정면 정본 얼굴 기준점 낙서 `make_doodle_front.py`: `.local/artifacts/c2007-front-ref/tools/make_doodle_front.py`
- 글꼴과 음악 위치: `shorts-edit` 0절

## 1. 기획과 대본

자료 읽기, 각도와 말투, 길이 계산, 문장 다듬기, 앞 자르기, 이탈 지점 진단은 `shorts-script`가 맡는다. 최신 이탈 분석 교훈은 atom과 이탈 분석 자료에서 확인한다.

```link
call: shorts-script
when: 숏츠를 맡아 대본을 쓸 때, 그리고 디렉터가 고치신 대본으로 이탈 지점 진단을 다시 할 때
```

### 게이트 1: 대본 확정

- 질문 형식과 회신 후 절차는 `shorts-script` 6절 「게이트 1: 대본 확정」을 따른다.
- 확정 대본은 작업 폴더 `lines_final.txt`에 저장한다. 대본 확정 전에는 영상 비용 질문을 올리지 않는다.

## 2. 레퍼런스와 컷 분할

모든 클립에 레퍼런스 3장을 고정 순서로 넣는다: `@Image1` 얼굴, `@Image2` 의상, `@Image3` 장소. MAGI-2 클립은 뒤에 `@Image4` 표정 시트, `@Image5` 고개 각도 시트를 추가한다.

의상과 장소는 숏츠 스튜디오 라이브러리를 먼저 조회해 맞는 자산이 있으면 다시 쓴다. 없어서 아래 절차로 새로 만들거나 사진을 받으면 라이브러리에 바로 올려 다음 편이 다시 쓰게 한다. 디렉터의 준비 요청을 기다리지 않는다. 조회와 등록은 `shorts-studio-command` 7절을 따른다.



- 얼굴: `seosoyoung-canon` 실사 정면(`pas-casual-front.png`, 푼 머리는 `modern-casual-front.png`)을 정본으로 쓴다. Seedance 2.5는 실사 정본을 실존 인물로 거절하므로 낙서 판을 쓰고(`seedance-video-gen` 3절), MAGI-2에는 낙서 없는 정면을 그대로 넣는다. 전역 프롬프트에 낙서와 레퍼런스 속 다른 옷을 외모에서 제외하도록 명시하고, 접촉판에서 얼굴을 확대해 낙서 잔존 여부를 확인한다.
- 표정 (MAGI-2 전용): 얼굴 정본에 맞는 표정 시트(`@Image4`)와 고개 각도 시트(`@Image5`)를 넣는다(`seosoyoung-canon` 2절). Seedance 2.5에는 넣지 않는다.
  - PAS 정면: `facs/realistic-pas-facs-12.png`, `angles/realistic-pas-angles-12.png`
  - 푼 머리: `facs/realistic-modern-facs-12.png`, `angles/realistic-modern-angles-12.png`
  - 사이키델릭 메이드: `facs/realistic-maid-facs-12.png`, `angles/realistic-maid-angles-12.png`
  - 연기 비트마다 칸 캡션으로 지정한다: `From 2.2s to 3.9s her expression is the "AU6+12 Duchenne Smile" cell of Image 4 and her head turn is the "30° 3/4 Left" cell of Image 5. Images 4 and 5 are expression and head angle references only; her face comes from Image 1 and her hair and outfit from Images 1 and 2. Ignore the captions and grid.` 시트에 없는 표정은 가까운 칸을 고르고 AU 코드와 근육 동작(`character-acting`)을 추가한다.
- 볼 붉은 기: 얼굴이나 의상 정면에 핑크 블러셔가 있으면 클립 생성 전 Nano Banana Pro로 제거한 판을 `@Image1`로 쓴다(`.local/artifacts/c1954-loop-transformer-shorts/refs/prompt_noblush.txt`, 2크레딧). 표정/고개 시트는 생성 모델로 다시 그리지 않는다. 시트의 점과 얼룩은 같은 시드 짝 비교에서 영상 얼룩에 영향이 없었고, 다시 그리면 표정이 바뀐다.
- 의상: 정본 실사 3면도가 있으면(사이키델릭 메이드: `psychedelic-maid-three-view.png`, 얼굴 `psychedelic-maid-front.png`) `faceless.py`로 얼굴을 회색 타원으로 가려 쓴다. 없으면 Higgsfield `gpt_image_2_6`(장당 약 2크레딧)으로 실사 3면도를 만들어 `faceless.py` 처리한다. 머리색 정본 일치 여부를 확인하고, 머리 모양을 바꾸면 전역 프롬프트에 `@Image1`의 머리 모양과 머리끈 무시를 명시한다. 실내 장면이면 가방을 제외한다.

```link
call: higgsfield-generate
when: 의상 3면도와 영상 클립을 만들 때 (비용 셈, 제출, 기다림, 내려받기)
```

- 장소: 주제와 맞는 생활감 있는 1인 공간을 쓰며 생성 이미지보다 실제 방 사진을 우선한다. 무료 사진은 인물 없음, 상업 이용과 가공 허용, AI 입력 금지 조항 없음을 확인해 라이선스를 노트에 적는다. Pexels는 `images.pexels.com`에서 직접 다운로드하며 Unsplash와 Pixabay 검색은 차단돼 있다. 사진이 없으면 품질 수식어(8K, 시네마틱)를 빼고 휴대폰 촬영, 단일 광원, 생활 흔적, 비대칭 구도, 글자 없음으로 생성한다(`research_de_ai.md`).
- 컷 분할: Seedance는 5~6편(편당 12~15초), MAGI-2는 문장당 1컷(최소 4초 생성 후 편집 절단)으로 나누고 컷마다 샷 크기, 앵글, 렌즈, 표정, 손동작을 지정한다.
  - 문장 단위로 카메라를 끊고, 한 문장 안에서는 컷을 바꾸지 않는다. 눈만 잡는 극단 클로즈업은 금지한다.
  - 정면 얼굴 클로즈업(얼빡샷)을 연속 사용하지 않으며, 같은 샷 크기와 앵글을 2컷 초과 잇지 않는다. 허리 위 미디엄, 무릎 위, 3/4 측면, 옆모습, 하이/로우 앵글, 책상이나 모니터 너머, 어깨 너머를 조합하고, 정면 클로즈업은 훅이나 반전 줄에만 쓴다.
  - 컷 분할표에 앵글 칸을 두고 프롬프트 카메라 줄에 인물 기준 방향, 높이, 거리와 렌즈를 적는다. 긴 원테이크는 느린 카메라 이동(호 회전, 천천히 밀어 들어가기)을 넣는다.
  - 위 1/4 제목 여백 확보를 위해 `locked-off phone camera about 1.5 m away`처럼 거리를 명시하고 삼각대 자리를 컷마다 변주한다. 프롬프트에 `tripod` 단어를 쓰지 않고 `No tripod, light stand, camera or any filming equipment is visible.`을 넣는다.
  - 모션 그래픽이나 끼워 넣는 자료가 뜨는 컷은 인물을 한쪽에 세워 머리 옆 벽을 비운다. 서소영이 화면에서 빠지는 컷은 만들지 않는다.
- 음성: MAGI-2 컷은 복제 목소리로 만든 대사 음성을 `--audio-references`로 넣어 입을 맞춘다. 음성은 줄 단위로 만들고 컷 음성은 그 컷 줄들의 음성을 이어 만든다(숏츠 스튜디오 발주 편은 `shorts-studio-produce`의 `voice`와 「컷 음성」). Seedance 컷은 대사를 스스로 소리 내므로 음성을 넣지 않는다.
- 프롬프트: `prompts/global.txt` + `c<N>_body.txt` -> `c<N>.txt`로 조합하고 클립당 8,000바이트 미만으로 유지한다.

```link
call: seedance-video-gen
when: 카메라, 컷, 장소를 프롬프트로 적을 때 (3절 함정과 4절 단계 1의 설계만 따르고 제출은 Higgsfield로 한다)
```

```link
call: seedance-acting-prompt
when: 대사와 표정, 손동작을 연기 비트로 적을 때
```

- 숏츠 프롬프트 규칙(`seedance-video-gen` 3절 일반 함정 병행 준수):
  - 형식은 「책상 위 휴대폰으로 찍은 자기 방 토크 영상, 색보정 없음」으로 적고 「영화 같은」을 금지한다. 음악, 효과음, 자막, 화면 글자를 생성 영상에 넣지 않는다.
  - 조명은 기구명(링라이트, 소프트박스 등)을 쓰지 않고 「카메라 바로 위의 크고 부드러운 정면 빛, 눈동자의 둥근 반사광」처럼 빛의 결과만 적는다.
  - 대사의 숫자는 한글로, 영어 고유명은 영어로 적는다. 영어로 끝소리가 누락되면 한글 음차로 바꿔 재촬영하고 자막은 영어로 둔다.
  - 연기는 크게 코믹하게 하며 대사 조각마다 초 구간, 표정, 손, 목소리를 지정하고 얼굴 생김새 유지를 명시한다.
  - 피부는 `soft, smooth, even natural skin exactly like reference image 1, uniform skin tone without blotches, freckles or mottling, no visible pores and no texture pattern on the forehead or cheeks`처럼 적는다. `real fine texture`, `never airbrushed`, `unretouched`는 쓰지 않는다(MAGI-2가 근접 컷에 주근깨와 얼룩을 지어낸다).
  - 빠른 발화를 지시한다: 전역 프롬프트에 `She speaks fast and crisply like a quick-talking Korean YouTuber, with almost no pause between sentences.`를 넣고 비트별 목소리 지시에도 빠르게를 적는다. 첫 클립이 느리면 나머지 클립은 `very fast`로 강화하고 기존 클립은 편집에서 가속한다(완성본 목표 초당 6.5음절 이상).
  - 한 줄 톤 다운 요청 시 카메라를 바꾸고 가장 큰 몸짓 하나만 줄인다(코믹한 손짓 전체를 빼지 않는다).
  - 말없는 웃음 비트(귀에 손 대고 끄덕이기, 끙끙대기, 멍한 얼굴)는 별도 비트로 적고 편집에서도 남긴다.
  - 숫자 손동작은 한국식으로 적는다(예: 일곱은 왼손 다섯과 오른손 V).

### 게이트 2: 비용 확인

`paid-api-cost.md`와 `higgsfield-generate` 2절에 따라 생성 전 예상 비용 확인을 받는다.

- 기본 경로: Higgsfield `seedance_2_5`, 모드 `omni_reference`, 720p, 9:16, 소리 켬. BytePlus 직결(`seedance-video-gen` 1~2절)은 Higgsfield 로그인이나 크레딧이 막혔을 때만 쓴다.
- 모델 선택: 카드 요청 지정 모델을 우선하고 미지정 시 Seedance 2.5를 쓴다.
  - Seedance 2.5 (3장 참조): 720p 초당 7크레딧, 480p 초당 3크레딧.
  - MAGI-2: 1080p 단일, 초당 2.5크레딧, 최소 4초. 표정/고개 시트를 함께 넣고, 완성본용 클립은 표준 4k 업스케일(초당 0.8크레딧)을 비용 셈에 포함한다. 복제 목소리(Seed Audio) 사용 시 견본에 오발음 단어가 있으면 제거된 견본을 쓴다(`.local/artifacts/soyoung-voice/README.md`).
  - 스튜디오급 근접 컷(대사 없는 미소, 끄덕임, 눈짓): Kling 4.0(`kling4_0`) `image-to-video`, 4k, 9:16에 정본 정면을 9:16으로 자른 판을 `--start_image`로 넣는다(5초 45크레딧). 첫 프레임이 정본이라 얼굴 닮음이 가장 높고 피부와 머리카락이 깨끗하다. 복제 목소리 입 맞춤을 받지 않으므로 대사 컷에는 쓰지 않는다.
- 비용 산출: 1크레딧 = 0.043달러. 클립 총 초 수에 재촬영 여유분 30초를 더해 계산한다.
- 첨부 및 선택지: 레퍼런스 판(`make_board.py`)과 컷 분할표를 첨부하고, 선택지는 「첫 클립만 먼저」(권함)와 「첫 클립 뒤 이어서(누적 상한 N크레딧)」로 구성한다.
- 누적 추적: 잡 앞뒤 `higgsfield account status --json`으로 남은 크레딧을 노트에 기록한다(실패 잡은 환불, 접수 503은 미차감). 상한 초과 리테이크는 디렉터 지시여도 사전 재확인한다(재촬영 상한은 2배 권함).

## 3. 첫 클립

```bash
D=$SCRATCH_WORKSPACE_DIR/.local/artifacts/c<카드번호>-<주제>-shorts
higgsfield account status --json | grep credits
```

카드 작업 폴더에 `batch.json`을 두고 컷, 프롬프트, 참조와 편집 명령을 정한다. 경로와 명령의 상대 경로는 모두 작업 폴더 기준이다. 인자 배열은 Higgsfield CLI에 그대로 전달하며 경로도 그 기준이다. 아래는 MAGI-2의 예다. Seedance는 승인받은 모델과 인자로 바꾼다.

```json
{
  "render": {
    "model": "magi_2", "tag": "t1",
    "args": ["--aspect_ratio", "9:16", "--resolution", "1080p", "--image-references", "refs/face.png"],
    "cuts": {
      "s1": {"prompt": "prompts/s1.txt", "args": ["--duration", "5", "--audio-references", "out/audio/s1.wav"]},
      "s2": {"prompt": "prompts/s2.txt", "args": ["--duration", "4", "--audio-references", "out/audio/s2.wav"]}
    }
  },
  "upscale": {
    "model": "bytedance_video_upscale",
    "args": ["--resolution", "4k", "--preset", "aigc", "--model_version", "standard", "--fps", "25"],
    "skin_clean": true,
    "mottle_ref": "refs/pas-casual-front.png",
    "cuts": {"s1": "out/s1_t1.mp4", "s2": "out/s2_t1.mp4"}
  },
  "compose": {
    "command": ["python3", "-P", "compose_c번호.py", "final_v1"],
    "output": "out/final_v1.mp4",
    "transcribe": [["python3", "-P", "transcribe.py", "out/final_v1.mp4"]]
  }
}
```

`compose`는 카드에서 직접 만드는 편에만 쓴다. 숏츠 스튜디오 발주 편은 `shorts-studio-produce` 「완성본 조립」대로 조립하고 `batch.json`에 `compose`를 두지 않는다. `compose.command`는 편 조립 스크립트다. `shorts-edit`대로 tempest 문서를 만들거나 고친 뒤 `tempest.py render <project_id> --out-dir out/render --outputs final,final720`로 내려받아 `final.mp4`는 `out/final_v1.mp4`(`compose.output`)에, `final720.mp4`는 X 사본 `out/final_v1_720.mp4`에 옮긴다. `x_output`은 적지 않는다(있으면 `shorts_batch.py`가 ffmpeg로 720p를 다시 만든다).

`transcribe`는 필요할 때만 적는다. 교차 받아쓰기는 `transcribe` 배열에 두 명령을 넣으며 유료 도구는 기존 비용 확인을 지킨다. 생성 모델, 참조와 컷별 인자는 승인된 계획대로 적는다.

```bash
BATCH="$AGENT_COMMON_FILES_DIR/skills/seosoyoung-shorts/scripts/shorts_batch.py"
python3 -P "$BATCH" render "$D/batch.json"
python3 -P "$BATCH" upscale "$D/batch.json"
python3 -P "$BATCH" compose "$D/batch.json"
```

첫 클립 확인 전에는 `render.cuts`에 첫 컷만 넣고, 확인 후 나머지를 추가한다. 렌더는 잡 없는 컷만 제출하고 길이, 크기, LUFS와 1초 접촉판 경로를 모아 준다. 채택할 컷은 접촉판과 아래 점검을 보고 모델이 판단한다. 업스케일은 채택해 실제 편집에 쓰는 컷만 `upscale.cuts`에 넣으며 원본 오디오를 다시 붙인다. 리테이크 때는 기존 파일을 보존하고 새 작업 폴더에서 해당 컷을 처리한다.

`upscale.skin_clean`이 true면 업스케일한 컷마다 `skin_clean.py`가 얼굴 둘레의 평탄한 피부에서만 점과 얼룩 대역을 줄인 `<컷>_up2k_clean.mp4`를 만든다. 생김새, 표정, 눈, 입, 머리카락은 그대로다. `mottle_ref`에 정본 정면을 주면 컷마다 얼룩 점수(정본 = 1.0)를 전후로 출력한다. tempest 화면 컷은 `_up2k_clean.mp4`를 쓴다.

렌더와 업스케일이 종료 코드 3이면 출력된 남은 컷과 다시 부를 명령을 쓴다. 잡 ID는 `out/jobs_<태그>.json`, `out/up_jobs.json`에 남으며 재호출은 저장된 잡부터 기다린다. 실패는 컷, 오류, `logs/` 원출력과 단계 종료 코드로 확인한다. 원격 대기는 heavy-work 슬롯을 점유하지 않는다.

클립마다 아래 7가지를 확인한다.

1. 접촉판: `ffmpeg -i out/c1_t1.mp4 -vf "fps=1,scale=240:-1,tile=8x3" -frames:v 1 out/c1_t1_contact.jpg`로 1초 간격 판을 확인한다(낙서 흔적, 의상/소품 이상, 장소, 자세, 허공 선). 손 모양이나 표정 구간은 0.5초 간격으로 추가 확인한다.
2. 교차 받아쓰기: `transcribe.py`(faster-whisper)와 `oa_tr.py`(gpt-4o-transcribe, 한국어 지시)로 대본 순서, 누락, 되풀이, 끼어든 말, 발음 뭉개짐을 대조한다. 두 엔진이 같은 단어를 동일하게 오인식하면 실제 뭉개짐으로 판단하고, 한 단어라도 다르게 들리면 결함 후보로 보고한다. 의심 구간은 몇 초만 잘라 재추출한다.
3. 컷 경계: 프레임 차분(장면 점수 0.25)으로 지시 위치 컷 여부와 원테이크 끊김 여부를 확인한다.
4. 소리 크기: `envelope.py`와 `ffmpeg -af ebur128`로 발화 구간과 음량을 확인한다.
5. 머리 위 여백: `shorts-edit` 3절 규격의 위 제목 시안을 얹어 얼굴 가림 여부를 확인한다.
6. 말 속도: 첫 말 시작~마지막 말 끝 구간 기준 대사 음절 수 / 초를 잰다. 초당 6음절 미만이면 나머지 클립 프롬프트를 `very fast`로 강화하고, 이미 만든 클립은 재촬영하지 않는다.
7. 얼룩: `python3 -P "$AGENT_COMMON_FILES_DIR/skills/seosoyoung-shorts/scripts/mottle_check.py" --ref refs/<정본 정면>.png out/c1_t1.mp4`로 얼굴 얼룩 점수(정본 = 1.0)를 잰다. MAGI-2 원본 근접 컷은 1.2~1.5가 보통이며 업스케일과 피부 후처리로 1.0 이하로 낮춘다. 재촬영 사유로 삼지 않는다.

### 게이트 3: 첫 클립 확인

첫 클립 영상, 접촉판, 확인 결과와 지시 대비 차이, 나머지 클립 예상 비용을 첨부해 질문한다. 선택지는 「나머지 이어서」(권함)와 「첫 클립 다시」다.

## 4. 나머지 클립

- 문제가 있는 줄은 5~8초 단컷으로 재촬영해 앞 컷의 쉼에서 이어 붙인다.
- 반복 재촬영에도 같은 단어가 뭉개지면 대체 표현을 여쭙고, 유지 결정 시 자막은 대본대로 적는다.
- 이야기를 해치지 않는 무해한 소품(귀걸이, 로고 등)은 재촬영하지 않고 질문에 명시한다.
- 원인 미표시 실패 시 `seedance-video-gen` 3절 금칙어부터 제거한다.
- MAGI-2는 짧은 치마 차림을 허리 높이에서 무릎 위까지 넓게 잡으면 nsfw로 거절하므로(크레딧 환불) 가슴 높이에서 책상 모서리 너머 엉덩이까지만 잡는다.
- 편집으로 해결 가능한 결함(되풀이 구절, 긴 쉼, 혀 튕김 잡음, 허공 선)은 재촬영하지 않고 `shorts-edit` 2절로 처리한다.

## 5. 편집

```link
call: shorts-edit
when: 클립이 다 모여 완성본을 엮을 때, 그리고 리테이크로 완성본을 다시 엮을 때
```

### MAGI-2 업스케일

- 완성본을 엮어 아래 점검표로 자가 수정한 뒤, 완성본에 실제 사용하는 클립만 표준 4k로 업스케일한다. 다시 조립하지 않고 피부 후처리판(`_up2k_clean.mp4`)을 올려 `cut.replace_media`로 화면 컷의 원본 영상만 바꾼 뒤(소리 클립은 그대로) 재렌더해 게이트 4에 올린다. 제작 도중에는 올리지 않으며 게이트 4 리테이크로 바뀐 클립만 다시 올린다.


- 출력은 2160x3840이며 렌더에서 1080x1920으로 축소된다. 프레임 수와 길이가 원본과 같아 복제 목소리 싱크가 유지된다. 재렌더 후 얼굴과 소품 글자를 원본과 100%로 대조한다.
- 비용은 입력 초당 0.8크레딧이다(`higgsfield generate cost`는 5초 기준값을 반환하므로 그대로 쓰지 않는다). 표준 4k는 2k보다 피부 얼룩이 적고 머리카락과 속눈썹이 또렷하다. 고급(pro)은 1080p와 2k 모두 주근깨를 새로 그리고 눈화장, 이, 소품 글자, 색을 변형하므로 사용하지 않는다.
- MAGI-2 근접 컷에서 관자놀이 머리카락과 귀를 가로로 긋는 빗살 줄무늬는 생성 단계에서 밝기에 생기는 한계이며, 시트를 바꿔도 줄지 않는다. burn-inspector(색 줄무늬 전용), 결 방향 평활, Topaz Hyperion 2.5(HDR 변환이라 색이 바램), Kling 3.0 Omni Edit(줄무늬는 남기고 기름 자국과 소품을 지움)로는 지워지지 않으므로 시도하지 않는다. 머리카락이 깨끗해야 하는 대사 없는 근접 컷은 Kling 4.0 스튜디오급 경로를 쓴다.

### 게이트 4: 완성본 검수와 리테이크

질문 전 아래 13개 항목을 자가 점검하고 수정한다.

1. 손 모양과 동작이 대사와 맞는가(숫자 손가락 포함).
2. 끼운 자료가 해당 대상 이야기가 시작되는 컷 첫 프레임부터 나오고, 이름/수치/주장 줄마다 자료가 붙으며, 자료 표시 중에도 서소영이 화면에 남는가.
3. 대사가 대본과 일치하며 뭉개짐, 누락, 되풀이가 없는가.
4. 끼운 화면 사이와 컷 직전에 인물이나 이전 컷이 한 프레임도 비치지 않는가.
5. 단어가 다른 뜻으로 오해될 발음이 없는가.
6. 위 제목과 아래 자막(몽돌 Black, 출처 줄은 몽돌 ExtraBold)이 `shorts-edit` 3절 규격을 따르고 영어 고유명이 영어로 표기되는가.
7. 말 속도가 초당 6.5음절 이상이고, 문장 사이 쉼이 0.22초 안팎이며, 쉼 절단 자리에서 몸이 튀지 않고, 말없는 웃음 비트가 0.8초 안으로 남았는가.
8. 이어져야 할 생각이 컷으로 끊기지 않으며, 한 자세가 지루하게 이어지거나 정면 얼굴 클로즈업이 연속되지 않고 컷마다 샷 크기나 앵글이 바뀌는가.
9. 표정과 몸짓이 크고 코믹하며, 톤 다운 줄이 밋밋해지지 않았고, 지시하지 않은 눈물이 없는가.
10. 위 제목과 출처 줄이 얼굴과 머리를 가리지 않는가.
11. 전체 길이가 60초를 넘지 않는가(유튜브 저작권 차단 기준).
12. 마무리 당부 컷이 2초 안쪽이며 끝 줄이 첫 줄을 되받아 닫고(수미쌍관) 마지막 대사 0.15초 뒤 끊겨 첫 프레임으로 이어지는가.
13. 얼굴 근접 컷의 얼룩 점수가 1.0 이하인가(`mottle_check.py --ref`, 정본 = 1.0).

- 카드 질문에 완성본 영상, 1초 접촉판, 변경 사항, 글꼴, 음악과 라이선스, 크레딧 누적, 남은 흠, 채널별 공개 문안(`shorts-publish`)을 함께 올려 「이대로 공개」를 한 번에 묻는다.
- 리테이크 반영 시 상한 초과가 예상되면 금액을 제시해 재확인한다. 쓰지 않게 된 클립은 삭제하지 않고 작업 폴더에 보존한다.

## 6. 3채널 공개

공개 업로드는 별도의 비공개 운영 스킬을 따릅니다.

## 기록

- 노트: 클립별 잡 ID, 사용/남은/누적 크레딧, 받아쓰기 결과, 재촬영 사유, 편집 판별 변경 사항/길이/음량.
- 인계 요약: 완성본 경로(원본 및 채널별 사본), 생성 명령, 도구와 글꼴, 음악 위치, 크레딧 합계.
- 공개 완료 후 `shorts-publish` 6절대로 atom `서소영의 서재 > 숏츠 발행 이력`에 카드를 남긴다.
- 반복 적용할 새 지적은 이 스킬, `shorts-script`, `shorts-edit`, `shorts-studio-produce`, `shorts-publish`, 또는 `seedance-video-gen` 3절에 반영한다.
