---
title: higgsfield-generate
description: 'Higgsfield CLI로 이미지, 영상, 3D, 오디오를 크레딧으로 생성하고, 실존 인물 얼굴을 Soul ID로 학습하고,
  완성 영상의 훅을 점수로 잰다(hub-node의 상자 밖 세션). "Higgsfield로 만들어줘", MAGI-2, Kling, Veo, Nano
  Banana, Soul, Seedream처럼 Higgsfield 모델을 쓰는 생성이나 숏츠 훅 점검을 요청받으면 사용한다. Seedance를 BytePlus로
  직접 부르면 seedance-video-gen, GPT Image를 OpenAI로 직접 부르면 gpt-image-gen이다.

  '
tags:
- skill
- common-skill
- higgsfield-generate
- skill-body
- higgsfield
- image-generation
- video-generation
source_path: skills/higgsfield-generate
id: pub_cf4133009ba9
category: skill
subcategory: common
updated_at: '2026-12-11T16:41:00.984Z'
---

# higgsfield-generate

Higgsfield CLI(`higgsfield`)로 이미지, 영상, 3D, 오디오, Soul ID를 생성하고 완성 영상의 훅과 주목도를 측정한다.

Higgsfield 지정 작업, Higgsfield 전용 모델(Kling, Veo, Nano Banana, Soul, Seedream, Wan, Minimax 등), 또는 한 계정 크레딧으로 여러 모델을 병용할 때 사용한다. BytePlus 직결은 `seedance-video-gen`, OpenAI 직결은 `gpt-image-gen`을 쓴다.

## 1. 실행 조건

- **노드**: CLI가 설치된 노드에서 실행한다. 미설치 시 `npm i -g @higgsfield/cli`로 설치한다(`curl ... install.sh | sh` 금지).
- **신뢰 세션**: 로그인 자격이 로컬 설정 파일에 있어 격리 샌드박스에서는 읽지 못한다. 상자 밖 신뢰 프리셋 세션(`lite-delegation` 「프리셋」)에서 실행한다.
- **인증 확인**: `higgsfield account status --json`이 `Session expired` 또는 `Not authenticated`로 실패하면 생성하지 않고 디렉터께 `higgsfield auth login`(브라우저 OAuth)을 요청한다(카드 담당은 `ask_card_question`의 `kind: "request"`).
- **호출 규칙**: `api.higgsfield.ai`를 `curl`로 직접 호출하지 않고 CLI에 `--json`을 붙여 쓴다. 청구 작업 공간(`higgsfield workspace`)은 임의로 바꾸지 않는다.
- 원격 생성 대기는 heavy-work runner로 감싸지 않는다.

## 2. 비용 확인

CLI 호출은 계정 크레딧을 차감하므로 공통 `paid-api-cost.md`를 적용한다.

1. 제출 전 잡마다 `higgsfield generate cost <모델> <create와 같은 인자> --json`(워크플로는 `higgsfield generate cost workflow <이름> ...`)으로 크레딧을 조회한다(잡 미생성, 로컬 파일 인자는 이때 업로드).
2. Ultra 플랜 최고 단가(`3000크레딧 = $129`, **1크레딧 = $0.043**)로 환산한다. 한 작업 누적 합계(재시도/재생성 포함)가 **24크레딧(약 $1.03) 이상**이면 제출 전 예상 크레딧과 달러를 제시해 확인받는다. 플랜 변경 시 공식 가격표(`https://higgsfield.ai/pricing.md`)의 최고 단가로 재계산한다.
3. 비용 산출 불가 항목(Soul 학습, `cost` 오류 모델)은 1달러 이상으로 간주해 사전 확인받는다.
4. 제출 전후 `higgsfield account status --json`으로 남은 크레딧을 확인해 실사용 크레딧을 보고한다(잔액 부족 시 제출 금지, 잡별 차감은 `higgsfield account transactions --json`).
5. 복수 시안은 저해상도/초안으로 선별한 뒤 채택본만 기본 품질로 생성한다.

참고 단가: `gpt_image_2_6` 기본 0.75크레딧, `nano_banana_flash` 1.5크레딧, `magi_2` 5초 12.5 / 10초 25크레딧, `seedance_2_5` 10초 720p 70크레딧(480p 또는 `--draft true` 30크레딧, 4k 280크레딧).

## 3. 모델 고르기

모델 ID와 인자의 정본은 라이브 카탈로그다. 이름을 지어내지 않고 `higgsfield model list --json` 또는 `higgsfield model get <id> --json`으로 확인한다(`cinematic_studio_video_4_0`, `cinematic_studio_3_0`은 `model get`으로만 조회 가능). 사용자가 지정한 모델은 후속 작업에도 유지한다.

### 이미지 (미지정 시 기본)

- 일반 생성/편집/디자인/텍스트: `gpt_image_2_6` (Flare는 별도 모델 `gpt_image_2_6_flare`).
- 움직이는 GIF / SVG: `gpt_image_2_6`에 첫 제출부터 `--output_format gif` 또는 `svg` 지정(SVG는 참조 이미지 불가).
- 만화/일러스트 캐릭터: `nano_banana_flash` (Nano Banana 2. `nano_banana_2`는 Nano Banana Pro 별칭).
- 실사 새 인물: `text2image_soul_v2` (시네마틱 스틸은 `soul_cinematic`).
- 참조 얼굴 유지/캐릭터 시트/실사 얼굴 편집: `seedream_v5_pro` (참조 최대 10장).
- 무인 장소/배경: `soul_location`. 로고/아이콘/벡터풍: `recraft_v4_1 --model_type vector`.
- 저비용/고속 요청 시: `nano_banana_2_lite`, `z_image`.

### 영상 (미지정 시 기본)

- 기본: `seedance_2_5` (4~30초, `480p`/`720p`(기본)/`1080p`/`4k`, 모드 `t2v`/`omni_reference`(매체 1개 이상 필수)/`video_edit`(참조 영상 정확히 1개)/`video_extension`). 구도/움직임 사전 확인 시 `--draft true` 사용 가능.
- MAGI-2: `magi_2` (지정 시 사용, `1080p` 고정, 기본 5초, 오디오 기본 켜짐, 시작/종료 프레임과 참조 매체 동시 사용 불가).
- 영상 스케치 수정/비율 변경: 워크플로 `draw_to_video`, `reframe` (`higgsfield workflow get <이름> --json`, `higgsfield generate workflow <이름> ...`).
- 저비용/고속 요청 시: `kling3_0_turbo`, `veo3_1_lite`, Seedance 1.5 Pro.

영상 프롬프트 설계는 아래 스킬을 따르고 제출만 이 스킬의 CLI로 수행한다.

```link
call: seedance-video-gen
when: 영상 프롬프트를 설계할 때 (4절 단계 0과 1의 설계만 따르고 BytePlus API는 부르지 않는다)
```

```link
call: magi-2-prompting
when: MAGI-2(magi_2) 영상 프롬프트와 참조 샷/타임라인/오디오 구조를 설계할 때
```

그림 캐릭터의 클레이 애니메이션 단편은 2D 일러스트부터 편집까지의 공정을 아래 스킬로 진행하고 각 생성의 제출은 이 스킬을 따른다.

```link
call: clay-animation
when: 그림 캐릭터로 클레이 애니메이션(스톱모션풍) 단편을 만들 때
```

### 기타

- **3D 메시 (GLB)**: `multi_image_to_3d` (`--image` 1~4장, 질감 필요 시 `--should_texture true`).
- **오디오**: 기본 `seed_audio`. 지정 시 `sonilo_music`, `mirelo_text_to_audio`(`--duration` 필수). 영상 모델 참조 오디오(`--audio`)와 혼동 금지.
- **훅/주목도 분석**: `brain_activity --video <파일>` (프롬프트 불필요). 보고에는 종합 점수, 최고 훅 초, 유지율, 최강/최약 영역, 보고서 URL만 정리한다.

### 함정

- 텍스트 전용 모델(`z_image`, `recraft_v4_1`, `soul_cast`, `soul_location`)에는 매체 인자를 넘기지 않는다.
- 매체 인자는 로컬 경로(CLI 자동 업로드), 업로드 UUID, 이전 잡 UUID를 받는다. 처음 쓰는 모델은 `higgsfield model get <id> --json`으로 인자 스키마를 확인한다.
- **참조 영상/오디오 코덱**: H.264 + AAC mp4만 넣는다(AV1/VP9/Opus mp4는 사유 없이 `failed` 발생). 제출 전 `ffprobe -v error -show_entries stream=codec_name -of csv=p=0 <파일>`로 확인하고 아니면 `ffmpeg -i <원본> -c:v libx264 -pix_fmt yuv420p -c:a aac <새 파일>.mp4`로 재인코딩한다.

## 4. 실행 절차

1. `higgsfield account status --json`으로 인증과 잔액을 확인한다.
2. `higgsfield model get <id> --json`으로 허용 인자를 확인한다.
3. 2절 기준으로 비용을 산출하고 필요 시 확인받는다.

서소영 숏츠 영상과 채택 컷 업스케일은 `seosoyoung-shorts`의 `shorts_batch.py`로 제출하고 대기한 뒤 다운로드한다. 완료 전 종료 코드 3이면 출력된 명령을 다시 실행해 저장된 잡을 기다린다. 생성 전 인증, 모델 인자와 비용 확인은 이 절의 1~3번을 따른다. 다른 작업은 기존 create/wait와 다운로드 절차를 따른다.

4. 제출한다(공통 `bash-timeout.md` 570초 준수):
   - 이미지/오디오: `higgsfield generate create <id> ... --wait --wait-timeout 9m --json` (Bash `timeout: 600000`).
   - 영상/3D/워크플로: `--wait` 없이 `create`로 잡 ID를 받고, 이후 `higgsfield generate wait <잡 ID> --timeout 9m --json`을 완료까지 호출마다 반복한다(백그라운드 금지).
   - 잡 ID 분실 시 `higgsfield generate list --json`에서 찾으며 중복 제출하지 않는다.
5. 결과 URL을 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/<작업>/`에 `curl -fL -o`로 다운로드해 직접 열어 확인한다(영상은 `seedance-video-gen` 단계 3 접촉판 확인).
6. 결과물(카드 담당은 `register_attachment`), 모델, 영상 길이, 실사용 크레딧과 환산 달러를 보고하고 잡 ID와 JSON 원문은 노트에 남긴다.

## 5. 얼굴 정체성 학습 (Soul ID)

실존 인물 얼굴을 여러 장면에서 유지할 때 사용한다(그림 캐릭터는 Nano Banana 2/Seedream 참조 사용).

1. Basic 이상 플랜 필수. 비용 산출 불가이므로 사전 확인을 받는다. 디렉터 외 타인 얼굴은 본인 동의 확인을 받은 사진만 사용한다.
2. 한 단어 이름과 각도/조명이 고른 선명한 얼굴 사진 5~20장을 준비한다.
3. `higgsfield soul-id create --name <이름> --soul-2 --image <경로> ... --json` (시네마틱/영상용은 `--soul-cinematic`).
4. `higgsfield soul-id wait <id> --timeout 9m --json`을 완료까지 반복한다.
5. 생성 시 `higgsfield generate create text2image_soul_v2 --prompt "..." --soul-id <id> --quality 2k --wait --wait-timeout 9m --json` (시네마틱은 `soul_cinematic`, 화풍 프리셋 `higgsfield preset list soul-v2`의 `--style_id`는 `--image`와 동시 사용 불가).
6. `higgsfield soul-id list --json`으로 조회하고 이름과 참조 ID를 인물 atom 카드/노트에 남겨 재학습을 막는다.

## 6. 오류 대응

| 오류 | 대응 |
|---|---|
| `Session expired` / `Not authenticated` | 디렉터께 `higgsfield auth login` 요청 |
| `Missing required params: prompt` (`brain_activity` `medias`) | 필수 인자(`--prompt` / `--video`) 추가 |
| `Invalid values` / `Unknown params` / `unknown model` | `model get` / `model list`로 스키마 확인 |
| `Minimum Basic plan required` | 플랜 부족 보고 |
| `Training failed` | 선명하고 각도가 다른 얼굴 사진 5장 이상 여부 점검 |
| 사유 없는 `failed` | 참조 영상/오디오 H.264+AAC 코덱 재인코딩 확인 |

이 스킬에 포함되지 않은 마케팅/상품/브랜드킷/웹사이트/페이스리스/썸네일 워크플로를 별도 요청받으면 업스트림(`higgsfield-ai/skills`)의 해당 문서를 참고하되 1, 2, 4절 규칙을 그대로 적용한다.
