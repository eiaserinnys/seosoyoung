---
axis:
- subject.identity
applies_to:
  media:
  - still
  operations:
  - generate
  - edit
sample_cues:
- 사이키델릭 메이드
- maid-character-sheet.png
- maid-mood-color.png
- black Victorian maid dress with gold trim
- striped knee-high socks
- hypnotic swirling concentric-ring irises, colors and rings exactly as the attached
  eye reference
title: psychedelic-maid-canon
description: '사이키델릭 메이드 캐릭터의 바뀌지 않는 외형(여러 색 동심원이 도는 눈, 검은 긴 컬 헤어, 메이드 본넷, 골드 트림 빅토리안
  메이드복, 줄무늬 니삭스)과 역할 분리된 3종 정본 레퍼런스(maid-character-sheet.png 인물 시트, maid-mood-color.png
  색감 시트, maid-eyes-ref.png 눈 정본)를 정의한다.

  '
tags:
- catalog-entry
- psychedelic-maid-canon
- catalog-body
source_path: catalogs/psychedelic-maid-canon
id: pub_d222e01f024a
category: catalog
subcategory: common
updated_at: '2026-11-29T17:29:45.142Z'
---

# psychedelic-maid-canon (사이키델릭 메이드 캐릭터 정본 및 역할 분리 시드)

사이키델릭 메이드 시리즈 이미지를 생성할 때 쓰는 캐릭터 외형 정본과 3종 레퍼런스(`maid-character-sheet.png` 인물 정본, `maid-mood-color.png` 색감과 분위기 정본, `maid-eyes-ref.png` 눈 정본)의 역할 분리 계약을 정의한다. 파일은 `$AGENT_COMMON_FILES_DIR/skills/psychedelic-maid/inputs/`에 있고, 같은 파일을 R2에 보관했다: [인물 정본](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/psychedelic-maid/maid-character-sheet.png), [색감 정본](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/psychedelic-maid/maid-mood-color.png), [눈 정본](https://pub-236dc9dc170e487faec4c8b5e2d084c6.r2.dev/pages/references/psychedelic-maid/maid-eyes-ref.png).

실사 메이드는 `seosoyoung-canon` 2절의 `canonical/realistic/psychedelic-maid-front.png`가 얼굴과 의상 기준이다(261130 디렉터 지시, 카드 #2009). 실사에서는 눈이 뱅글뱅글 돌지 않고 눈 정본 색의 동심원 무늬 컬러 렌즈를 낀 정도로 둔다.

## 1. 역할 분리된 3종 정본 레퍼런스 (`provides_input: [prompt_cues, image_refs]`)

인물 시트와 색감 정본은 한 컷에 동시에 섞어 넣지 않으며, 단계마다 역할을 분리해 투입한다. 눈 정본은 컬러 단계에서 색감 정본과 함께 넣는다.

| 항목 ID | 파일 경로 (`$AGENT_COMMON_FILES_DIR/skills/psychedelic-maid/`) | 역할 | 투입 단계 |
|---|---|---|---|
| `#character-sheet` | `inputs/maid-character-sheet.png` | **인물과 의상 정본**: 흰 배경 + 정면 전신. 의상, 헤어, 신발, 줄무늬 니삭스, 골드 트림까지 정리된 캐릭터 시트 | 1단계 9컷 선화 시안에 인물 참조로 넣어 외형을 맞춘다 |
| `#mood-color` | `inputs/maid-mood-color.png` | **색감과 분위기 정본**: 마젠타, 시안, 딥블랙, 노랑 스파클과 사이키델릭 소용돌이 배경 톤 | 3단계 컬러화의 두 번째 첨부(인물과 색감 참조). 첫 번째 첨부는 2단계 선화 정본이다 |
| `#eyes` | `inputs/maid-eyes-ref.png` | **눈 정본**: 색감 정본에서 SAM 3로 잘라 낸 두 눈의 홍채. 색과 동심원 고리 모양의 기준 | 3단계와 4단계의 세 번째 첨부. 눈 색과 고리 모양을 이 그림 그대로 따르게 한다 |

세 파일은 2026-10-26에 서재 갤러리 v4 기준으로 다시 만들었다. 색감 정본은 v4 3단계 컬러 채택본이고, 눈 정본은 그 그림에서 SAM 3로 홍채만 잘라 냈으며, 인물 시트는 그 그림을 인물 참조로 넣어 새로 생성한 뒤 눈을 눈 정본에 맞췄다. 단계별 프롬프트 틀은 같은 폴더의 `prompts/`에 있다.

## 2. 바뀌지 않는 외형 (`cues`)

- **눈 (가장 중요한 고유 표식)**: 홍채가 여러 색 고리가 겹친 동심원이고, 최면하듯 뱅글뱅글 돈다. 색과 고리 모양은 눈 정본(`#eyes`)을 그대로 따르며, 글로 색을 지정해 새로 만들지 않는다. 선화 단계(1, 2단계)는 얼굴을 십자로만 두므로 해당하지 않고, 컬러 단계(3, 4단계)에서 이 눈이 빠지면 이 캐릭터가 아니다 (`hypnotic swirling concentric-ring irises, colors and rings exactly as the attached eye reference`)
- **헤어**: 검은 긴 머리, 자연스러운 컬, 메이드 본넷 아래 양옆으로 흘러내림 (`long black hair with natural curls flowing down both sides beneath a white frilly maid bonnet`)
- **의상**: 검은 빅토리안 메이드 드레스, 골드 트림, 흰 에이프런과 프릴 (`black Victorian maid dress with gold trim, crisp white apron and frills`)
- **양말과 신발**: 흑백 가로 줄무늬 니삭스, 검은 메리제인 슈즈 (`black-and-white horizontal striped knee-high socks, black Mary Jane shoes`)
- **고유 색감 키**: 마젠타, 시안, 딥블랙, 노랑 스파클, 사이키델릭 소용돌이 (`psychedelic magenta, cyan, deep black, yellow sparkles, swirling neon background`)

## 3. 다른 카탈로그와의 조합 및 충돌 규칙

- **표정과 고개 각도(`character-acting`)**: AU 코드와 고개 회전 프롬프트(`cues`)를 그대로 조합한다. 단, 서소영 전용 표정/각도 시트 이미지는 넣지 않는다.
- **카메라 구도(`camera-framing`)**: 1단계 9컷 선화 시안 시트를 설계할 때 샷 크기와 앵글 용어(`cues`)를 조합한다. 서소영 선화 구도 이미지는 넣지 않는다.
- **배색(`color-palette`)**: 이 캐릭터는 고유 색감 키(`#mood-color`)가 정본이므로 범용 `color-palette` 100선을 덧씌우지 않는다.

