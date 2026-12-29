---
title: mirli-audio
description: 'GPU에서 Mirli(audio.cpp) 로컬 오디오 모델로 효과음, 환경음, BGM, 다국어 TTS, 보이스 클로닝 WAV를
  생성할 때 쓴다. 오디오 생성 시 상업 허용과 비상업 프로토타입 라이선스 구분 가드가 필요할 때 사용한다. 일본어 CPU 전용 TTS만 필요하면
  irodori-tts를 쓴다.

  '
tags: []
source_path: skills/mirli-audio
id: pub_e2026065ccdd
category: skill
subcategory: common
updated_at: '2026-12-24T13:56:42.827Z'
---

# mirli-audio

GPU에서 `$AGENT_COMMON_FILES_DIR/skills/mirli-audio/scripts/mirli_audio.py`로 `audio.cpp` 추론 서버(`audiocpp_server`)를 온디맨드 HTTP API로 띄워 효과음, 환경음, 음악, 다국어 TTS, 보이스 클로닝 WAV를 생성하고 종료 즉시 VRAM을 비운다.

## 적용 조건과 실행 경계

- **GPU 추론 노드**: GPU 노드(`gpu-node`)에서 실행한다. 다른 노드에서는 `gpu-node`에 원격 세션을 띄워 위임한다. 그래픽카드 작업은 한 번에 하나만 돌리므로 GPU를 쓰는 `generate`는 아래 예시처럼 `flock "$GPU_LOCK_PATH"`으로 감싸고, 자리가 차 있으면 날 때까지 기다린다(정본 `node-model-selection`).
- **모델 선택 경계**: GPU 장치 접근과 로컬 신경망 추론이 포함되므로 상자 밖 신뢰 프리셋과 Anthropic 모델 배제(`$AGENT_COMMON_FILES_DIR/skills/node-model-selection/scripts/select_model.py --gpu --no-anthropic`)를 적용한다.
- **자원 및 저장 경로 경계**: 상시 백그라운드 데몬이나 49개 도구 내장 MCP 서버를 띄우지 않는다. 모델 가중치와 런타임은 git 저장소 밖 로컬 경로(`MIRLI_DATA_DIR`, 기본 `$HOME/.local/share/mirli`)에만 둔다.
- **음성 윤리 제약**: 동의 없는 실존 인물의 목소리를 복제하거나 사칭하지 않는다.
- 일본어 CPU 전용 TTS만 필요할 때는 CPU 전용 일본어 TTS 스킬로 넘긴다.

## 라이선스 3등급 가드

- **`commercial` (1등급, MIT / Apache-2.0)**: 기본 허용한다. 회사 업무와 상업 프로젝트에 쓴다.
- **`noncommercial` (2등급, 비상업 및 조건부 상업)**: 기본 차단한다. 개인 프로토타입과 내부 실험에서만 `--allow-noncommercial`을 붙여 허용한다. 상업 프로젝트는 `--commercial-only`로 강제 차단한다.
- **`unverified` (3등급) 및 미등록 모델**: 플래그와 무관하게 항상 차단한다.

## 모델 카탈로그 선택

용도별 모델, VRAM 호환성, 3등급 라이선스 상세는 아래 카탈로그에서 고른다.

```link
pick: catalog
axis: [audio.mirli-models]
note: 용도별(효과음, 환경음, 음악, TTS, 보이스 클로닝) 모델과 3등급 라이선스 상세를 고를 때
```

## 공용 CLI

모든 명령은 성공 시 stdout에 JSON 1줄을 출력한다.

```bash
M="$AGENT_COMMON_FILES_DIR/skills/mirli-audio/scripts/mirli_audio.py"
python3 "$M" check
python3 "$M" install-runtime
python3 "$M" models --commercial-only --max-vram-mb 10000
python3 "$M" pull --model audiocpp-midashenglm-gen --commercial-only
flock "$GPU_LOCK_PATH" python3 "$M" generate --model audiocpp-midashenglm-gen --text "gentle rain on leaves" --duration 5 -o out.wav --commercial-only
```

- `check`: GPU 여유 VRAM, `audiocpp_server` 및 CUDA/NCCL 라이브러리 경로, 설치된 모델을 JSON으로 확인한다.
- `install-runtime`: Linux x64 CUDA 12.8 `audiocpp_server`, `libcudart`, `libnccl.so.2`를 `MIRLI_DATA_DIR/runtime`에 설치한다.
- `models`: `--category`, `--tier`, `--commercial-only`, `--max-vram-mb`, `--recommended-only`, `--installed` 필터로 카탈로그를 조회한다.
- `pull`: 선택한 모델 가중치를 내려받는다. 상업 허용이 아니면 `--allow-noncommercial` 없이 거부한다.
- `generate`: `audiocpp_server`를 임시 포트로 띄워 모델을 적재하고 WAV를 만든 뒤 `unload`와 서버 종료로 VRAM을 해제한다. `--text-file`, `--lyrics`, `--lyrics-file`, `--voice-ref`, `--voice-id`, `--steps`, `--seed`, `--guidance`, `--option KEY=VAL`, `--auto-pull`을 지원한다.

## 작업 순서

1. `check`를 실행해 GPU 여유 VRAM과 런타임 설치 여부를 확인한다.
2. `server_bin`이 비어 있으면 `install-runtime`으로 CUDA 12.8 서버와 라이브러리를 설치한다.
3. 상업 프로젝트면 `models --commercial-only --max-vram-mb 10000`으로 후보를 고른다. 프로토타입 실험이면 카탈로그에서 2등급 여부를 확인한다.
4. `pull`로 모델 가중치를 내려받는다.
5. `generate`로 WAV를 생성한 뒤 `ffprobe`로 샘플레이트, 채널, 재생 길이를 확인하고, 출력 JSON의 `vram_after_mb`가 `vram_before_mb` 수준으로 복귀했는지 확인한다.

## 함정

- Linux CUDA 12.8 공식 릴리스에는 `audiocpp_cli`가 없고 `audiocpp_server`만 들어 있으므로 래퍼가 서버를 직접 구동해 HTTP API로 제어한다.
- `audiocpp_server`는 `libnccl.so.2`를 요구하며 `install-runtime`이 `nvidia-nccl-cu12` 휠에서 자동 설치한다.
- WSL2 기본 `PATH`에는 `/usr/lib/wsl/lib`가 빠져 있으므로 래퍼가 `nvidia-smi` 경로를 자동 보강해 `cpu` 폴백을 막는다.
- 12 GB VRAM을 초과하는 모델은 12 GB GPU에서 OOM이 나므로 제외하고, 10 GB 이상 모델은 실행 전 여유 VRAM을 확인한다.

