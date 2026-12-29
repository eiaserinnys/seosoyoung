---
title: clay-animation
description: '그림 캐릭터로 30~60초 클레이 애니메이션(스톱모션풍) 단편을 2D 치비 일러스트, 클레이 질감 변환, 9칸 콘티, 칸별
  MAGI-2 애니화, 12.5fps 편집 순서로 만든다. "클레이 애니로 만들어줘", "클레이메이션 영상", 캐릭터로 감성 단편 콘티를 짜서 영상으로
  옮기자는 요청에 사용한다. 제출과 비용은 higgsfield-generate, MAGI-2 프롬프트 문법은 magi-2-prompting, 실사
  서소영이 설명하는 숏츠는 seosoyoung-shorts다.

  '
tags:
- skill
- common-skill
- clay-animation
- skill-body
source_path: skills/clay-animation
id: pub_f5fa9d69727c
category: skill
subcategory: common
updated_at: '2026-12-11T16:40:48.613Z'
---

# clay-animation

그림 캐릭터로 30~60초 클레이 애니메이션 단편을 만든다. 공정은 2D 일러스트, 클레이 질감 변환, 콘티 그리드, 칸별 시작 그림과 끝 그림, MAGI-2 애니화, 음악과 편집 순서다. 모든 생성은 Higgsfield CLI로 하며 인증, 인자 확인, 비용 확인, 제출과 대기는 아래 스킬을 따른다.

```link
call: higgsfield-generate
when: 각 단계의 생성을 제출하기 전 (인증, 인자 확인, 비용 확인, 제출과 대기)
```

## 1. 단계와 게이트

| 단계 | 모델 | 산출 | 디렉터 확인 |
|---|---|---|---|
| 1 2D 일러스트 | `nano_banana_3` 2k | 무대형 정면 한 장 | |
| 2 클레이 변환 | `seedream_5_5` 2k | 같은 구도의 클레이 마스터 샷 | |
| 3 콘티 그리드 | `nano_banana_3` 4k | 3x3 아홉 칸 | 게이트 1: 콘티와 예상 비용 |
| 4 시작과 끝 그림 | 잘라내기, `nano_banana_3` 2k 편집 | 칸별 1920x1080 | |
| 5 애니화 | `magi_2` 칸당 4~6초 | 칸별 클립 | |
| 6 음악 | `elevenlabs_music_v2_5` | 총 길이보다 1초 긴 연주곡 | |
| 7 편집 | ffmpeg | 완성본과 미리보기 시트 | 게이트 2: 완성본 |

- 게이트 1에는 콘티 보드(아홉 칸과 칸별 한 줄 설명)와 예상 크레딧(MAGI-2 총 초 x 2.5, 끝 그림, 음악, 재생성 예산)을 함께 올린다. 비용 대부분이 5단계이므로 콘티가 확정되기 전에 MAGI-2를 돌리지 않는다.
- 작업 폴더 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/<작업>/`를 `prompts/`, `img/`, `panels/`, `start/`, `clips/`, `audio/`, `logs/`로 나눈다. 프롬프트는 파일로 쓰고 `--prompt "$(cat <파일>)"`로 넘긴다.
- 고칠 때는 고칠 칸이 생긴 단계로 돌아간다. 의상이나 화풍을 바꾸면 1단계부터, 카메라 자리나 칸 내용을 바꾸면 3단계부터, 동작만 바꾸면 5단계의 그 칸만 다시 한다.

## 2. 2D 일러스트 (1단계)

- 참조 두 장의 역할을 나눈다. Image 1은 화풍 기준(`STYLE reference only`, 방과 소품과 인물 배치는 베끼지 않음), Image 2는 인물 정체성(`identity only`)이다.
- 화풍 기준 그림이 없으면 아래 카탈로그에서 치비나 그림책 화풍을 골라 그 그리드 그림을 Image 1로 쓴다.

```link
pick: catalog
axis: [style.art]
optional: true
note: 화풍 기준 그림이 없을 때만
```

- 정본 인물은 이야기 배경에 맞는 정본 의상의 삼면도를 Image 2로 넣는다.

```link
pick: catalog
axis: [subject.identity]
optional: true
note: 정본 인물이 나올 때만
```

- 인물은 3등신 치비로 그린다. 둥근 머리, 점 눈과 작은 입의 단순한 얼굴, 큰 색 덩어리 몇 개로 줄인 의상이다. 실사 비율과 잔 디테일은 클레이로 옮기면 덜 귀엽다.
- 장면은 16:9 정면 무대 세트처럼 소품을 적고 크게, 색은 4~5색 제한 팔레트로 쓴다. 이후 칸에 나올 소품의 이름, 색, 자리를 여기서 모두 정한다.
- 끝에 `No text, no letters, no logos.`를 붙이고 `--batch_size 2`로 두 장을 받아 고른다.

## 3. 클레이 변환 (2단계)

- `seedream_5_5`에 Image 1 = 1단계 그림, Image 2 = 클레이 재질 기준을 넣는다. 첫 문장은 `Recreate Image 1 as a photograph of a handmade claymation miniature set.`이고, Image 2에서는 재질과 마감(무광 찰흙, 지문, 펠트와 니트, 얕은 심도, 필름 그레인)만 가져오라고 쓴다.
- 1단계의 구도, 카메라, 배치, 팔레트, 소품 목록, 인물과 의상 묘사를 다시 적어 고정한다. 재질 기준 그림이 없으면 Image 2 없이 재질 문장만 쓴다.

## 4. 콘티 그리드 (3단계)

- `nano_banana_3 --resolution 4k`에 Image 1 = 클레이 마스터 샷, Image 2 = 2D 일러스트(`design reference only`)를 넣고 `3x3 storyboard grid of nine keyframes, overall 16:9, each panel 16:9, separated by thin white gutters, read left to right, top to bottom`으로 그린다.
- 공통 문단에 인물, 의상, 소품, 조명을 `in every panel`로 되풀이한다. 카메라는 정면 무대형 미디엄와이드와 미디엄 위주로 두고 클로즈업은 둘 이하로 한다.
- 칸마다 `Panel N (샷 크기, 카메라 자리): 인물 행동, 표정, 소품 상태`를 한 문단씩 쓴다. 표정은 칸마다 적는다.
- 안과 밖, 문 너머처럼 공간 관계가 그 칸의 요점이면 창살이나 유리 반사로 안팎을 나타내지 않고 그 관계가 가림 없이 보이는 카메라 자리를 고른다(창밖 동작은 집 바깥에서 창을 보는 샷).
- 동작으로 생겨나거나 바뀌어야 하는 것(손끝으로 그리는 그림, 매듭 풀기, 불 끄기)은 그 동작 전 상태로 그린다(`still plain and blank, nothing drawn on it yet`).

## 5. 시작 그림과 끝 그림 (4단계)

- 흰 거터로 칸을 자른다. 세 채널 최솟값이 235를 넘는 픽셀을 흰색으로 보고, 열과 행의 흰 비율이 0.97을 넘는 줄을 거터로, 그 사이 200px이 넘는 구간을 칸으로 잡아 안쪽 4px을 더 잘라 낸다.
- 칸을 가운데 기준 16:9로 자르고 `scale=1920:1080:flags=lanczos`로 키워 시작 그림을 만든다.
- 컷 끝에 꼭 도달할 상태(그림이 완성됨, 불이 꺼짐, 표정이 바뀜)가 있으면 끝 그림을 만든다. `nano_banana_3`에 Image 1 = 시작 그림을 넣고 `Edit Image 1. Keep the same composition, camera, ... exactly. Change only ...`로 바뀌는 것 하나만 쓴 뒤 같은 크기로 맞춘다.

## 6. MAGI-2 애니화 (5단계)

프롬프트 블록과 문법은 아래 스킬을 따른다.

```link
call: magi-2-prompting
when: 칸별 영상 프롬프트를 쓸 때 (패턴 C 시작과 종료 프레임, 시네마그래프)
```

- `--image-references`를 쓰지 않는다. MAGI-2는 참조를 세게 따라가 장면이 참조 쪽으로 끌려간다. `--start-image`만 주고 끝 상태가 있는 칸만 `--end-image`를 더한다.
- 칸당 4~6초, `--aspect_ratio 16:9`로 하고 효과음과 앰비언트를 위해 오디오는 켠다.
- 블록 순서는 `SCENE CONTEXT`(길이, 단일 연속 테이크, `handmade claymation stop-motion miniature film`, 인물과 의상), `CAMERA AND LENS`(`miniature set photography, 50 mm, locked tripod`), `WHAT MOVES`(초 단위 구간 2~3개), `WHAT STAYS STILL`, `LIGHTING`, `AUDIO`, `POSITIVE LOCKS`다. 끝 그림이 있으면 SCENE CONTEXT에 `moving from the start image to the end image`를 쓴다.
- 칸마다 달라지는 것은 WHAT MOVES와 카메라 자리뿐이다. 인물 묘사, 클레이 질감 잠금, 금지 항목은 스크립트에서 공통 조각으로 만들어 모든 칸에 같은 글로 넣는다.
- 생겨나는 것은 `a clear line appears only where her fingertip has just passed; the drawing is never there before it`처럼 동작과 함께 생긴다고 쓴다. 공간 관계는 WHAT STAYS STILL에서 다시 잠근다.
- 대사는 한 칸에만 보이스오버(입술 정지)로 넣는다. 나머지 칸 AUDIO 끝에는 `No speech, no music.`을 쓴다.
- 아홉 칸을 한 번에 제출하고 `generate wait`로 차례로 받는다.

## 7. 음악과 편집 (6, 7단계)

- 음악은 `elevenlabs_music_v2_5 --duration <총 길이+1> --force_instrumental true`로 만든다. 프롬프트에 악기, BPM, 보컬과 드럼 없음, 끝은 길게 끄는 화음을 쓴다.
- 편집은 ffmpeg `filter_complex` 한 번으로 한다.
  - 클립마다 `fps=25,scale=1920:1080,setsar=1,format=yuv420p,settb=AVTB`, 오디오는 효과음 칸 `loudnorm=I=-27`, 대사 칸 `I=-19`.
  - 컷 사이 `xfade=transition=fade:duration=0.3`과 `acrossfade=d=0.3`, 처음 0.8초 페이드인, 끝 1.2초 페이드아웃.
  - 음악은 `loudnorm=I=-24` 뒤 대사 칸 구간에서 `volume` 0.42, 나머지 0.75로 두고 앞 1초, 끝 2.5초 페이드.
  - 영상 마지막에 `fps=12.5,fps=25`를 걸어 같은 그림을 두 장씩 보여 스톱모션처럼 끊는다.
  - `amix=normalize=0,alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5`, `libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart`, AAC 192k로 낸다.
- 미리보기 시트는 칸마다 가운데 프레임 한 장을 3x3으로 붙인다.

## 8. 검수

- 칸마다 0.5초 간격 프레임 시트를 만들어 콘티와 대조한다. 안팎과 좌우 관계, 생겨나는 것의 순서, 새로 생긴 인물과 사물, 화면 글자를 보고, 안팎은 크게 확대해 창살과 몸의 앞뒤 겹침까지 확인한다.
- 말소리는 VAD로 말 구간을 찾고 faster-whisper로 받아쓴다. 대사 칸은 원문과 같아야 하고, 다른 칸에서 `no_speech_prob`이 높은 받아쓰기는 환각으로 본다.
- 가로줄 잔상은 클립 프레임의 시간 평균에서 행 평균의 이웃 차를 보고 찾는다. 튀는 행이 있으면 그 칸을 위아래로 조금 잘라 다시 키운다.
- 12.5fps는 `tblend=all_mode=difference` 평균이 0에 가까운 프레임과 큰 프레임이 번갈아 나오는지로 본다. 음량은 완성본 `ebur128`이 -16 LUFS 근처인지 본다.
- 실패한 칸만 한 블록을 고쳐 다시 뽑고 편집은 처음부터 다시 돌린다.

## 9. 비용 기준

아홉 칸 45초 한 벌은 2D 두 장 약 1.5, 클레이 1.5, 4k 그리드 2, 끝 그림 장당 0.75, MAGI-2 112.5크레딧에 음악을 더해 약 120~130크레딧(약 5.5달러)이다. 칸을 다시 뽑으면 그 칸 초 x 2.5크레딧이 더 든다. 실제 단가는 제출 전 `higgsfield generate cost`로 다시 잰다.

