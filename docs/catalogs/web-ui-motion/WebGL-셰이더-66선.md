---
title: WebGL 셰이더 66선
description: ''
tags:
- web-ui-motion
- motion-table
source_path: catalogs/web-ui-motion/CATALOG.md/WebGL 셰이더 66선
id: pub_8a529274d1d5
category: catalog
subcategory: common
updated_at: '2026-10-29T05:05:35.458Z'
---

# web-ui-motion: WebGL 셰이더 (66선)

WebGL로 그리는 배경, 재질, 인쇄 질감, 이미지 효과, 과학 시뮬레이션이다. 셰이더 문자열은 React와 상관없이 옮겨 쓸 수 있다.

- Subframe Motion 갈래: WebGL & shaders
- 원본 페이지: `https://www.subframe.com/motion/<예제>`, 미리보기: `https://www.subframe.com/motion/previews/<예제>.webp`
- 코드는 Motion MCP의 `get_motion_example`(slug는 예제 칸의 값)으로 받는다. 받는 법과 옮기는 법은 이 카탈로그의 루트 본문에 있다.
- 추가 패키지 없이 WebGL로 그린다(`paper-swarm`만 WebGL2가 필요하다). WebGL을 쓸 수 없으면 CSS 대체 화면이 남는다. 비고 `이미지`는 이미지 자산을 불러오는 예제다.

## 배경과 분위기

| 예제 | 이름 | 쓰는 곳 | 비고 |
|---|---|---|---|
| `aurora-curtain` | Aurora background shader | 밤하늘 오로라 배경 |  |
| `eclipse-corona` | Eclipse glow shader | 관측소, 축제, 출시의 일식 빛 |  |
| `storm-volume` | Volumetric cloud shader | 기후, 영화, 몰입형 이야기의 입체 구름 |  |
| `tidal-caustics` | Water caustics shader | 물빛이 어른거리는 숙박, 수영복 배경 |  |
| `ink-current` | Ink marbling shader | 출판물, 판화 느낌의 마블링 배경 |  |
| `paper-swarm` | 3D floating paper particles | 떠다니는 종이 조각, 기록 보관소 분위기 |  |
| `point-cloud-wave` | 3D point cloud wave | 연구, 데이터, 소리 정체성의 점 구름 물결 |  |
| `lunar-regolith` | Moon surface shader | 우주, 재료 과학의 달 표면 |  |
| `contour-terrain` | Topographic contour shader | 야외, 지리 이야기, 표지의 등고선 지형 |  |
| `riso-overprint` | Risograph grain shader | 리소그래프 잉크 낟알 배경, 섹션과 표지 |  |
| `slipstream` | Fluid hero text shader | 제목 글자가 배경 흐름을 만드는 히어로(글자는 선택 가능) |  |
| `sonic-orb` | Voice assistant orb | 음성 비서의 듣기와 말하기를 모양으로 구분하는 구 |  |
| `heat-signature` | Thermal heatmap shader | 열화상 같은 강조, 생성형 장식 |  |

## 재질

| 예제 | 이름 | 쓰는 곳 | 비고 |
|---|---|---|---|
| `liquid-chrome` | Liquid metal chrome shader | 물질감이 필요한 출시 히어로의 액체 크롬 |  |
| `brushed-alloy` | Brushed metal shader | 하드웨어, 오디오 제품의 헤어라인 금속 |  |
| `metal-emblem` | Embossed metal text shader | 글자 표식에 금속 엠보싱 빛 |  |
| `poster-sphere` | Engraved 3D sphere shader | 판화처럼 새긴 3D 구 |  |
| `fluted-prism` | Fluted glass shader | 골진 유리 너머 브랜드 그림(글자는 따로 둠) |  |
| `frosted-orbit` | Frosted glass shader | 젖빛 유리 재질, 제품 공개 마스크 |  |
| `dichroic-film` | Iridescent film shader | 포장, 화장품의 무지갯빛 박막 |  |
| `diffraction-disc` | Iridescent CD shader | CD 같은 회절 무지개 |  |
| `velvet-dunes` | Velvet fabric shader | 패션, 음악 표지의 벨벳 |  |
| `jacquard-thread` | Woven textile shader | 실 단위로 조절하는 직물 짜임 |  |
| `cellular-stone` | Voronoi stone shader | 건축, 재료 모음의 보로노이 돌 |  |
| `walnut-cut` | Wood grain shader | 자르는 면에 따라 바뀌는 나뭇결 |  |
| `crystal-growth` | Crystal raymarching shader | 보석, 재료 모음의 결정 |  |
| `porcelain-candling` | Thickness-dependent ceramic transmission shader | 두께에 따라 빛이 비치는 도자기 |  |
| `wet-finish` | Paintable wet material and clearcoat shader | 무광과 코팅 마감 차이를 칠해 보기 |  |
| `folded-paper-light` | Faceted relief shader | 접힌 종이 면의 빛과 그늘 |  |
| `highlight-headroom` | Interactive highlight roll-off shader | 밝은 반사가 잘려 나가는 정도를 조절해 보기 |  |
| `borrowed-shadow` | Draggable cutout with area-light shadows | 끌어 옮기면 그림자가 따라 부드러워지는 오려 낸 조형 |  |
| `wrap-a-mark` | Curved-surface graphic placement shader | 곡면 포장 위에 로고 놓아 보기 |  |

## 인쇄 질감과 패턴

| 예제 | 이름 | 쓰는 곳 | 비고 |
|---|---|---|---|
| `halftone-sculpture` | Halftone dot shader | 예술 출판, 전시 정체성의 망점 |  |
| `cmyk-proof` | CMYK halftone shader | CMYK 망점 판 어긋남 조절 |  |
| `ascii-relief` | ASCII art shader | 이미지를 글자 밀도로 바꾸는 ASCII 아트 |  |
| `edge-etch` | Edge detection shader | 밝기 경계를 선화로 바꾸기 |  |
| `moire-weave` | Moiré pattern shader | 클럽 포스터, 음악 축제의 모아레 |  |
| `guilloche` | Guilloché pattern shader | 회원증, 한정판, 초대장의 기요셰 무늬 |  |
| `truchet-ribbon` | Truchet tile pattern shader | 끝이 이어지는 트루셰 타일 무늬 |  |
| `lenticular-grid` | Lenticular flip shader | 보는 각도에 따라 바뀌는 렌티큘러 |  |
| `mirror-chamber` | Kaleidoscope shader | 무늬 하나를 반사 개수만큼 접는 만화경 |  |
| `phosphor-trace` | Oscilloscope CRT shader | 오디오 도구, 기술 브랜드의 오실로스코프 CRT |  |
| `light-fibre` | Fiber optic light shader | 통신, 광기술의 광섬유 빛 |  |
| `relief-parallax` | Parallax relief shader | 보는 각도에 따라 파인 깊이가 보이는 부조 |  |

## 이미지 효과와 전환

| 예제 | 이름 | 쓰는 곳 | 비고 |
|---|---|---|---|
| `noise-threshold` | Noise dissolve transition | 진행 값으로 정확히 감고 되감는 노이즈 디졸브 |  |
| `pixel-dissolve` | Pixelated logo reveal | 로고, 섹션 그림을 픽셀로 흩었다 모으기 |  |
| `crease-reveal` | Paper fold shader | 인쇄물을 한 번 접었다 펴며 질감 보여 주기 |  |
| `cyanotype-bloom` | Growing botanical shader | 청사진처럼 자라나는 식물 무늬 |  |
| `prism-carousel` | Refraction image carousel | 굴절로 넘어가는 이미지 캐러셀 | 이미지 |
| `ribbon-gallery` | Ribbon image transition | 리본처럼 휘어 넘어가는 이미지 전환 | 이미지 |
| `wake-image` | Water ripple image effect | 정지 사진에 손 지나간 물결 | 이미지 |
| `slit-scan` | Slit-scan image shader | 시간 어긋남을 조절하는 슬릿 스캔 |  |
| `feedback-echo` | Feedback trail shader | 앞 프레임을 남기는 잔상 |  |
| `recursive-aperture` | Infinite zoom shader | 끝없이 빨려 드는 확대 |  |

## 과학, 광학, 시뮬레이션

| 예제 | 이름 | 쓰는 곳 | 비고 |
|---|---|---|---|
| `chladni-plate` | Cymatics particle shader | 진동판 공명 무늬(클라드니) |  |
| `magnetic-field` | Magnetic field lines shader | 연구, 과학 정체성의 자기장 선 |  |
| `gravitational-lens` | Lens distortion shader | 중력 렌즈 왜곡 |  |
| `prismatic-dispersion` | Prism light shader | 프리즘 분광, 분해를 보여 주는 공개 |  |
| `julia-atlas` | Fractal shader | 복소평면 프랙털 탐색 |  |
| `reaction-lab` | Reaction-diffusion shader | 반응 확산 무늬가 자라는 재질 |  |
| `flow-memory` | Fluid simulation shader | 손짓의 속도가 계속 실려 가는 유체 | 이미지 |
| `liquid-bridge` | Interactive liquid coalescence shader | 액체가 붙었다 떨어지는 순간 |  |
| `ripple-memory` | Water ripple shader | 번져 나가는 물결 반사 면 |  |
| `boolean-studio` | SDF raymarching shader | 더하기, 빼기, 교차로 깎는 SDF 조형 |  |
| `gyroid-cutaway` | Gyroid raymarching shader | 자이로이드 구조를 잘라 보는 단면 |  |
| `kiln-section` | Interactive capped cross-section shader | 분해 없이 벽과 빈 공간을 보여 주는 단면 |  |

