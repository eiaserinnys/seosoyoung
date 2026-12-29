---
axis:
- audio.mirli-models
applies_to:
  media:
  - audio
  operations:
  - plan
  - generate
sample_cues:
- audiocpp-midashenglm-gen
- audiocpp-ace-step
- audiocpp-qwen3-tts-1-7b-base
- audiocpp-stable-audio-3-sfx
title: mirli-audio-models
description: 'Mirli(audio.cpp) 로컬 오디오 생성 시 용도별(효과음, 환경음, 음악, 다국어 TTS, 보이스 클로닝) 추천
  모델, VRAM 요구량, 3등급 라이선스 분류(상업 허용, 비상업 또는 조건부 프로토타입 전용, 미확인 차단)를 고를 때 쓴다.

  '
tags: []
source_path: catalogs/mirli-audio-models
id: pub_c99d2e1d329b
category: catalog
subcategory: common
updated_at: '2026-12-20T22:59:29.763Z'
---

# mirli-audio-models

Mirli(`audio.cpp`) 로컬 오디오 모델 67종의 용도, VRAM 요구량, 3등급 라이선스 분류 기준이다. 전체 67종 목록과 상세 라이선스 사유는 `mirli_audio.py models`로 실시간 조회한다.

## 1. 3등급 라이선스 분류 기준

- **1등급 `commercial` (34종, MIT / Apache-2.0)**: 기본 허용한다. 회사 업무와 상업 프로젝트에 안전하게 쓴다.
- **2등급 `noncommercial` (25종, 비상업/연구 전용 7종 + 조건부 상업 18종)**: 기본 차단한다. 매출, MAU, 지역, GPL, 게이트, 비상업 연구 제약이 있으므로 개인 프로토타입과 내부 실험에서만 `--allow-noncommercial`로 허용한다. 상업 프로젝트는 `--commercial-only`로 강제 차단한다.
- **3등급 `unverified` (8종) 및 미등록 모델**: 라이선스 미선언, 원문 미열람, 제3자 또는 학습 출처 미확인 모델이다. 플래그와 무관하게 항상 차단한다.

## 2. 용도별 추천 모델과 VRAM 호환성 (12 GB VRAM 기준)

### 효과음과 환경음

별도 환경음 카테고리 없이 `sfx` 카테고리의 생성 모델로 만든다.

- **상업 허용 (1등급)**: `audiocpp-midashenglm-gen` (Apache-2.0, 3.5 GB, 검증됨, 최대 30초)
- **프로토타입 전용 (2등급)**: `audiocpp-stable-audio-3-sfx` (Stability AI Community 연매출 100만 달러 미만, 2.5 GB, 검증됨, 최대 120초)

### 음악과 BGM

- **상업 허용 (1등급)**:
  - `audiocpp-ace-step` (MIT, 4.0 GB, 검증됨, 최대 60초, 가사 지원)
  - `audiocpp-ace-step-base` (MIT, 4.0 GB, 최대 60초)
- **프로토타입 전용 (2등급)**:
  - `audiocpp-stable-audio-3-small-music` (Stability AI Community 연매출 100만 달러 미만, 2.5 GB, 검증됨, 기악 최대 120초)
  - `audiocpp-minimax-music3` (MiniMax-Music3 Community, 10.0 GB 경계, 검증됨, 최대 120초, 가사 필수)
- **차단 예시 (3등급)**: `audiocpp-heartmula` (라이선스 원문 미확인)

### 다국어 TTS와 보이스 클로닝

- **상업 허용 (1등급)**:
  - `audiocpp-qwen3-tts-1-7b-base` (Apache-2.0, 3.3 GB, 보이스 클로닝)
  - `audiocpp-chatterbox-turbo` (MIT, 1.8 GB, 검증됨, Perth 워터마크 포함)
  - `audiocpp-chatterbox` (MIT, 3.0 GB, 레퍼런스 음성 필수 보이스 클로닝)
  - `audiocpp-cosyvoice3` (Apache-2.0, 4.0 GB, 최대 120초)
  - `audiocpp-voxcpm2` (Apache-2.0, 3.6 GB)
  - `audiocpp-kokoro` (Apache-2.0, 0.6 GB, 초경량 49보이스, 최대 300초)
  - `audiocpp-irodori-tts-v4-small` (MIT, 1.9 GB, 일본어)
- **프로토타입 전용 (2등급)**:
  - `audiocpp-fish-audio` (비상업 연구 전용, 3.0 GB, 레퍼런스 음성 필수)
  - `audiocpp-pocket-tts` (CC-BY-4.0 gated 및 화자 별도 라이선스, 2.0 GB, 26보이스)
  - `audiocpp-supertonic-3` (BigScience Open RAIL-M, 0.8 GB)
- **차단 예시 (3등급)**:
  - `audiocpp-vibevoice` (MIT이나 모델 카드에 연구 전용 의도 명시)
  - `audiocpp-index-tts2` (저장소 라이선스 메타 누락)
  - `audiocpp-dots-tts-edit` (라이선스 불명)
  - `audiocpp-irodori-tts-v4-1-anime` (학습 음성 출처 미문서화)

### 음성 변환, 음원 분리, 전사 (보조 유틸리티)

- **상업 허용 (1등급)**: `audiocpp-qwen3-asr-0-6b` (Apache-2.0, 2.0 GB, 검증됨, ASR), `audiocpp-miocodec-vc` (MIT, 0.7 GB, VC), `audiocpp-meanvc2` (Apache-2.0, 1.5 GB, VC)
- **프로토타입 전용 (2등급)**: `audiocpp-htdemucs-6s-sep` (가중치 연구 전용, 1.0 GB, 검증됨, 음원 분리), `audiocpp-seed-vc-singing` (GPL-3.0, 2.5 GB, 검증됨, 보컬 변환)
- **차단 예시 (3등급)**: `audiocpp-rvc` (제3자 구성요소 및 음성 출처 미확인), `audiocpp-bs-roformer-sep` (체크포인트 라이선스 미선언), `audiocpp-mel-band-roformer-sep` (LICENSE 파일 부재)

## 3. 12 GB VRAM 초과 모델 (12 GB 기준 제외 대상)

아래 모델은 12 GB VRAM을 초과하므로 12 GB GPU에서 제외한다.

- `audiocpp-minimax-h3` (35.9 GB, 한국 포함 지역 제한)
- `audiocpp-dramabox` (21.1 GB, LTX-2 Community)
- `audiocpp-controlfoley` (16.0 GB, CC-BY-NC-4.0)
- `audiocpp-ace-step-xl-turbo` (14.0 GB, MIT)
- `audiocpp-ace-step-xl-sft` (14.0 GB, MIT)

`audiocpp-kugelaudio` (12.0 GB, MIT, 워터마크 포함)와 `audiocpp-minimax-music3` (10.0 GB)는 실행 전 `check`로 여유 VRAM을 반드시 확인한다.

