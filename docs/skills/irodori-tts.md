---
title: irodori-tts
description: 'CPU만으로 도는 로컬 음성 합성(irodori-cpu, Irodori-TTS v5)으로 일본어 음성을 만들거나 보이스 클로닝,
  긴 글 낭독 WAV를 생성할 때 쓴다. 유료 API 없이 무료 오픈소스 로컬 TTS가 필요할 때 사용한다.

  '
tags: []
source_path: skills/irodori-tts
id: pub_55da4318a3b3
category: skill
subcategory: common
updated_at: '2026-12-12T18:15:27.743Z'
---

# irodori-tts

CPU만으로 도는 로컬 일본어 음성 합성 런타임 `irodori-cpu`(Irodori-TTS v5)를 공용 CLI 하나로 부른다. 무료 오픈소스이고 유료 API와 GPU가 필요 없다.

## 적용 조건과 제약

- 일본어 중심이다. 한국어는 공식 지원이 아니므로 한국어 내레이션에 쓰지 않는다. 영어는 일본어보다 품질이 낮다.
- 동의 없는 실존 인물의 목소리를 복제하거나 사칭하지 않는다. 레퍼런스 음성은 쓸 권리가 있는 것만 쓴다.
- 라이선스는 `irodori-cpu`가 Apache-2.0이고, `Irodori-TTS-v5-Small`, `Irodori-TTS-v5-Small-MF`, `Semantic-DACVAE-Japanese-32dim`, `modernbert-ja-310m`은 모두 MIT다.
- 출력은 `pcm_s16le` 48000 Hz 모노 16비트 WAV다.

## 노드별 실행 기준

- AVX-512 지원 노드(권장): `irodori-tts-v5-mf`를 int8 6스레드로 돌리면 약 1.5배속(실시간보다 빠름), peak RSS는 약 3.0 GiB다. 추론은 `$AGENT_COMMON_FILES_DIR/skills/heavy-work-verify/scripts/heavy_verify.py`로 감싸고 `--threads`는 4에서 6으로 제한하며 워커를 상시 띄워 두지 않는다.
- AVX-512 미지원 노드(보조): AVX-512가 없어 plain 커널이 단일 코어에 걸린다. `irodori-tts-v5-mf` int8 기준 RTF 약 15, peak RSS 약 2.0 GiB다. 짧은 문장을 비실시간으로 만들 때만 맞고 긴 글은 AVX-512 지원 노드에서 돌린다.
- 미설치 노드: 공식 릴리스의 `install.sh --no-modify-path`로 `$HOME/.local/bin/irodori-cpu`를 설치한 뒤 `irodori_tts.py pull`로 모델을 받는다. 릴리스 압축 파일 약 0.9MB(푼 실행 파일 약 2.4MB)와 모델 q8_0 약 1.65GB가 든다.

`check`의 JSON에서 `avx512`와 `kernel_mode`로 그 노드의 속도 등급을 먼저 본다.

## 모델 선택

- `irodori-tts-v5-mf`(기본, 4스텝): 빠른 합성. `--instructions`, 발화 태그(`[笑い]`, `<whisper>...</whisper>`), `--voice` 클로닝을 지원하고 `--voice-caption`은 지원하지 않는다.
- `irodori-tts-v5`(40스텝, 가이드): `--voice-caption`으로 텍스트 설명에서 음색을 만들 때만 쓴다. MF보다 약 6배 느리며 `--steps 16`으로 줄일 수 있다.

## 공용 CLI

```bash
I="$AGENT_COMMON_FILES_DIR/skills/irodori-tts/scripts/irodori_tts.py"
python3 "$I" check
```

- `check`: 바이너리, 버전, 모델, `avx512`, `kernel_mode`를 JSON으로 보인다.
- `pull`: 모델을 내려받는다. `--model`로 `irodori-tts-v5`도 받는다.
- `say`: 한 텍스트를 WAV로 만든다. `--text` 또는 `--text-file`, `-o 출력.wav`가 필요하고 옵션은 `--precision`(기본 int8), `--threads`, `--voice`, `--voice-caption`, `--instructions`, `--speed`, `--steps`, `--seed`다.
- `voice`: 레퍼런스 WAV로 `.voice.gguf` 음색 파일을 만든다. WAV 합계는 120초 이내, 권장은 30초 이상이다. 만든 파일은 `say`와 `read-aloud`의 `--voice`에 넘긴다.
- `read-aloud`: 긴 글을 문장 단위로 자동 분할해 하나의 WAV로 잇는다. `out_of_range`가 나는 조각은 쉼표 기준으로 재귀 분할한다. `--pause`(문장 사이), `--paragraph-pause`(문단 사이)로 쉼을 정하고, 중단된 작업은 `--resume --parts-dir <조각 폴더>`로 이어서 만든다.
- 성공하면 stdout에 JSON 한 줄을 낸다. 작업 파일과 캐시는 `$SCRATCH_WORKSPACE_DIR` 아래 작업 폴더에 둔다.

`hub-node`에서 도는 형식은 아래와 같다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/heavy-work-verify/scripts/heavy_verify.py" --timeout 300 -- python3 "$I" say --text-file 원고.txt --threads 4 -o 출력.wav
```

## 작업 순서

1. `check`로 바이너리와 모델 두 개가 잡히는지, 이 노드의 `avx512`와 `kernel_mode`가 무엇인지 확인한다. 없으면 `pull`로 받는다.
2. 클로닝이 필요하면 `voice`로 `.voice.gguf`를 먼저 만든다. 음색 설명으로 만들 때는 `irodori-tts-v5`와 `--voice-caption`을 쓴다.
3. 짧은 문장을 `say`로 만들어 속도(RTF)와 음질을 먼저 본다. 맞으면 같은 옵션과 `--seed`로 본 작업을 돌린다.
4. 긴 글은 원고를 파일로 저장해 `read-aloud --text-file`로 넘긴다. 셸 인용 문제를 피하고 `--resume`으로 이어 만들 수 있다.
5. 결과 WAV를 `ffprobe`로 열어 `pcm_s16le`, 48000 Hz, 모노, 길이를 확인하고 실제로 들어 본다.

`--instructions`는 말투와 감정을 자연어로 준다. 발화 태그는 원고 안에 직접 쓴다.

```bash
python3 "$I" say --instructions "落ち着いた低めの声で、ゆっくり" --text "[笑い]ありがとうございます。<whisper>内緒ですよ。</whisper>" -o 출력.wav
```

## 함정

- `irodori-tts-v5-mf`에 `--voice-caption`을 주면 실패한다. 음색 설명이 필요하면 `irodori-tts-v5`를 쓰거나 `voice`로 음색 파일을 먼저 만든다.
- `--voice`와 `--voice-caption`은 함께 줄 수 없다.
- 단발 `say`는 한 번에 최대 60초 분량이다. 그보다 긴 글은 `read-aloud`로 만든다.
- 클로닝 레퍼런스는 30초 이상의 깨끗한 단일 화자 WAV가 좋다. 잡음, 배경 음악, 여러 화자가 섞이면 음색이 흔들린다.
- 같은 문장도 `--seed`에 따라 억양이 달라진다. 맞는 결과를 찾으면 seed를 기록해 두고 같은 값으로 다시 만든다.

## 영상 편집과 이어 쓰기

생성한 WAV를 영상에 얹거나 자막 시각을 맞추거나 효과음과 섞을 때만 아래 카탈로그를 본다. 음성만 만들면 읽지 않는다.

```link
pick: catalog
axis: [video.tooling]
optional: true
note: 생성한 음성을 영상 편집, 자막 시각 정렬, 효과음과 엮을 때만
```

