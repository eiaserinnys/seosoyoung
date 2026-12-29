---
title: docling-parse
description: 'GPU에서 `ibm-granite/granite-docling-v2-2b`(Apache 2.0) 로컬 VLM으로 스캔 PDF,
  병합 표, LaTeX 수식, 코드 블록이 포함된 문서를 마크다운, JSON, DocLang으로 구조화 파싱할 때 쓴다. 외부 전송 없는 로컬 문서
  보안이 필요할 때 사용하며, 단순 URL 아티클이나 일반 텍스트 PDF URL은 URL 추출 도구로 처리한다.

  '
tags:
- skill
- common-skill
- docling-parse
source_path: skills/docling-parse
id: pub_b980ad2acab5
category: skill
subcategory: common
updated_at: '2026-12-24T13:56:41.095Z'
---

# docling-parse

GPU에서 `$AGENT_COMMON_FILES_DIR/skills/docling-parse/scripts/docling_parse.py`로 `ibm-granite/granite-docling-v2-2b`를 단발 자식 프로세스로 구동해 PDF와 이미지를 마크다운, JSON, DocLang으로 변환하고 종료 즉시 VRAM을 비운다.

## 적용 조건과 용도 경계

- **문서 유형 경계**: 일반 텍스트 위주의 웹 문서와 단순 PDF URL은 가벼운 URL 추출 흐름을 우선 사용하고, 스캔 PDF, 병합 표(`rowspan`/`colspan`), LaTeX 수식, 코드가 많은 논문과 기획서, 로컬 PDF 및 이미지 구조화 파싱에 이 스킬을 쓴다.
- **라이선스와 보안**: `Apache-2.0` 상업 허용 라이선스이며, 외부 API 전송 없이 로컬 GPU에서만 추론하므로 대외비 및 내부 문서에 안전하다.
- **실행 노드와 모델 선택 경계**: GPU 노드(`gpu-node`)에서 실행한다. 다른 노드에서는 `gpu-node`에 원격 세션을 띄워 위임한다. 로컬 VLM 다운로드, GPU 구동, 실측이 포함되므로 상자 밖 신뢰 프리셋과 Anthropic 모델 배제(`$AGENT_COMMON_FILES_DIR/skills/node-model-selection/scripts/select_model.py --gpu --no-anthropic`)를 적용한다. 그래픽카드 작업은 한 번에 하나만 돌리므로 GPU를 쓰는 `parse`는 아래 예시처럼 `flock "$GPU_LOCK_PATH"`으로 감싸고, 자리가 차 있으면 날 때까지 기다린다(정본 `node-model-selection`).
- **자원 및 저장 경로 경계**: 상시 백그라운드 데몬이나 상시 MCP 서버를 띄우지 않으며, 모델 가중치와 파이썬 3.11+ 격리 가상환경은 git 저장소 밖 로컬 경로(`DOCLING_DATA_DIR`, 기본 `$HOME/.local/share/granite-docling`, `venv/`와 `hf-cache/`)에만 둔다.

## 확정 런타임 기준 (실측)

- Python 3.11+, `torch==2.11.0+cu128`, `transformers>=5.23.0`, `docling-core>=2.110.0`, `pypdfium2`, `pillow`, `bfloat16`, `sdpa`, PDF 144 DPI.
- 실측 피크 VRAM은 약 4.5~4.8 GB로 12 GB 한계 내에서 양자화 없이 안정 동작한다.

## 공용 CLI

모든 명령은 성공 시 stdout에 JSON 1줄을 출력한다.

```bash
D="$AGENT_COMMON_FILES_DIR/skills/docling-parse/scripts/docling_parse.py"
python3 "$D" check
python3 "$D" install-runtime
python3 "$D" pull
flock "$GPU_LOCK_PATH" python3 "$D" parse input.pdf -o out.md --json-out out.json --doclang-out out.dt --pages 1-3 --dpi 144 --auto-pull
```

- `check`: GPU 여유 VRAM, 격리 가상환경 패키지(`runtime_ready`), 모델 캐시(`model_cached`), 라이선스를 JSON으로 확인한다.
- `install-runtime`: `DOCLING_DATA_DIR/venv`에 Python 3.11+ 가상환경과 검증된 `torch==2.11.0+cu128`, `transformers>=5.23.0`, `docling-core>=2.110.0`, `pypdfium2`, `pillow`를 설치한다.
- `pull`: Hugging Face에서 `ibm-granite/granite-docling-v2-2b` 가중치를 `DOCLING_DATA_DIR/hf-cache`에 내려받는다.
- `parse`: 단발 워커 프로세스로 PDF나 이미지를 변환한다. 주요 옵션은 `-o`/`--output`, `--format`(`markdown`, `json`, `doclang`), `--json-out`, `--doclang-out`, `--pages`, `--dpi`, `--tasks`, `--auto-pull`, `--dtype`, `--attn`, `--device`, `--timeout`이다.

## 작업 순서

1. `check`를 실행해 `runtime_ready`와 `model_cached`, GPU 여유 VRAM을 확인한다.
2. `runtime_ready`가 `false`면 `install-runtime`을 실행해 Python 3.11+ 격리 가상환경을 구성한다.
3. `model_cached`가 `false`면 `pull`을 실행하거나 `parse` 호출에 `--auto-pull`을 준다.
4. `parse`로 PDF나 이미지를 변환한다.
5. 출력 JSON에서 `vram_after_mb`가 `vram_before_mb` 수준으로 복귀했는지와 변환 결과 파일(`-o`, `--json-out`, `--doclang-out`)을 확인한다.

## 함정

- GPU 노드 기본 `python3`는 3.10이지만 `transformers>=5.23.0`은 Python 3.11 이상이 필요하다. 외곽 `docling_parse.py`는 표준 라이브러리 전용이므로 시스템 `python3`로 그대로 실행하면 내부에서 `DOCLING_DATA_DIR/venv`의 Python 3.11 워커를 띄운다.
- `torch 2.16.0`은 WSL2 CUDA 가용성 조회에서 종료 코드 139가 재현되므로 `install-runtime`은 검증된 `torch==2.11.0+cu128`을 기본 설치한다.
- WSL2 기본 `PATH`에는 `/usr/lib/wsl/lib`가 빠져 있어 래퍼가 `nvidia-smi` 경로를 자동 보강한다.
- `docling-core`의 `repair_unescaped_text=True` 변환 시 모델이 CDATA 안에 `&amp;`를 넣은 구절은 마크다운에 `&amp;amp;`로 남을 수 있다(JSON에는 텍스트가 보존된다).
- 자유 형식 지시 프롬프트는 지원하지 않으며 기본 `<doclang>` 또는 허용 태스크 7종(`ocr`, `table`, `formula`, `picture`, `code`, `layout`, `detailed`)만 `--tasks`로 지정한다.

