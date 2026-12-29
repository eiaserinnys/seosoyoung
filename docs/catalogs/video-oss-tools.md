---
axis:
- video.tooling
applies_to:
  media:
  - video
  - audio
  - code
  operations:
  - plan
  - generate
  - edit
sample_cues:
- whisperX 단어 단위 자막 시각
- librosa 박자 beat_track
- Openverse 효과음 CC0
- Manim 수식 그래프 애니메이션 투명 MOV
- Remotion 투명 ProRes 4444 덮개
- GSAP useGsapTimeline SplitText
- three.js ThreeCanvas 3D 물리 파티클
- anatomy-reveal 분해 영상
- 지도 이야기 콜라주 영상
- irodori-cpu 로컬 일본어 TTS 보이스 클로닝
title: video-oss-tools
description: '코드로 영상을 그리고 다듬는 오픈소스 도구(Remotion, GSAP, Manim, three.js, Lottie, Blender,
  whisperX, librosa, Openverse, FFmpeg, irodori-cpu)를 하려는 일로 고른다. 수식과 그래프 애니메이션, 코드로
  그리는 장면과 3D, 투명 덮개 영상, 단어 단위 자막 시각, 음악 박자 맞추기, 무료 효과음 찾기, 무료 로컬 CPU TTS로 일본어 음성 합성과
  보이스 클로닝(irodori-cpu), 지도 이야기 콜라주 영상에 맞는 도구와 라이선스, 붙이는 법을 찾을 때 쓴다. AI 클립 생성과 웹 UI
  움직임은 다루지 않는다.

  '
tags:
- catalog-entry
- video-oss-tools
- catalog-body
source_path: catalogs/video-oss-tools
id: pub_3da099b8fdaa
category: catalog
subcategory: common
updated_at: '2026-12-12T18:15:07.484Z'
---

# video-oss-tools (코드로 영상을 그리고 다듬는 오픈소스 도구)

AI로 장면을 생성하는 도구가 아니라, 코드로 장면을 그리거나 편집에 쓸 시각과 소리를 재는 오픈소스 도구를 하려는 일로 묶은 카탈로그다. 디렉터가 공유하신 @edosan_ai 게시물(2026-11-28, 「Muse에 오픈소스 20개를 붙이면 영상 제작 스튜디오가 된다」)의 도구 20개를 261129에 리포마다 확인해(GitHub 설명, README, 라이선스, 마지막 커밋) 우리 숏츠 편집에 실제로 붙는 것만 실었다. 게시물의 「20개 모두 동작 확인」, 「할리우드급」은 확인하지 않은 주장이라 옮기지 않는다. 날짜는 261129 기준이다. 설치와 실행은 하지 않았고, Openverse 검색만 한 번 실제로 불러 봤다. 보관(archived)된 리포는 없었다.

## 쓰는 곳과 쓰지 않는 곳

- 쓴다: 숏츠 완성본을 엮을 때 지금 틀로 만들기 어렵거나 손이 많이 가는 것(수식과 그래프 애니메이션, 코드로 그리는 장면과 3D, 단어 단위 자막 시각, 음악 박자 맞추기, 효과음 찾기). 숏츠 밖에서 코드로 설명 영상이나 발표 영상을 만들 때.
- 쓰지 않는다: 클립 생성(Higgsfield, Seedance)은 이 카탈로그가 아니다. 웹 화면의 UI 움직임은 `web-ui-motion` 카탈로그, 카메라 무빙과 장면 전환의 이름은 `camera-motion` 카탈로그다.
- 지금 틀이 먼저다. 숏츠는 파이썬과 FFmpeg로 엮고 모션 그래픽을 투명 영상 덮개로 얹는다. 새 도구는 그 덮개(투명 MOV)나 시각 표를 만드는 데 끼워 쓰고 틀 전체를 바꾸지 않는다. 틀로 충분하면 들이지 않는다.

## 하려는 일별 도구

| 하려는 일 | 도구와 리포 | 라이선스 | 붙는 자리와 쓰는 법 |
|---|---|---|---|
| 자막을 단어 단위 시각에 맞추기, 말소리 처음과 끝 찾기 | whisperX (`m-bain/whisperX`) | BSD-2-Clause | faster-whisper로 받아 적은 뒤 wav2vec2 강제 정렬로 단어 시각을 다시 맞춘다. 한국어 정렬 모델 `kresnik/wav2vec2-large-xlsr-korean`이 기본으로 잡힌다. 조각 잇기의 말소리 경계와 자막 시각에 쓴다. 받아 적는 엔진이 지금 쓰는 faster-whisper와 같아서 두 엔진 교차 확인의 두 번째 엔진이 되지는 못한다. 화자 분리는 Hugging Face 토큰과 동의가 필요해 쓰지 않는다 |
| 음악 박자에 컷, 낙서, 모션 그래픽 맞추기 | librosa (`librosa/librosa`) | ISC | `librosa.beat.beat_track`으로 박자, `librosa.onset.onset_detect`로 소리가 시작하는 시각을 잡아 25fps 프레임 번호로 바꾸고, 조각 경계와 손글씨가 튀어나오는 시각을 그 칸에 맞춘다. 음악 후보를 견주는 대사 대역 비율과 RMS도 이 라이브러리로 잴 수 있다 |
| 효과음 찾기(쉭, 뿅, 종소리) | Openverse API (`WordPress/openverse`) | 코드 MIT, 소리는 건마다 CC | 키 없이 `https://api.openverse.org/v1/audio/?q=whoosh&license_type=commercial`로 찾는다(익명 1분 100회, 하루 1,000회, 261129 응답 머리). 결과마다 `license`와 `attribution`이 있으니 노트에 남기고, CC BY는 유튜브 설명에 출처를 적는다. CC0만 고르면 표기 걱정이 없다. Freesound 결과의 `url`은 고음질 미리듣기 mp3다. 음악은 CC여도 유튜브 저작권 청구가 붙을 수 있어 지금처럼 편집 스킬의 음악 절 곡을 먼저 쓰고, 여기서는 효과음 위주로 찾는다 |
| 수식, 그래프, 기하 설명 애니메이션 | Manim Community (`ManimCommunity/manim`) | MIT | 파이썬이라 지금 틀과 같은 자리에서 돈다. `manim -t -r 1080,1920 --fps 25 scene.py 장면이름`이 투명 MOV를 내어 모션 그래픽 덮개로 바로 얹는다. #1951 소수 계단과 Li 곡선 같은 자리다. 값은 지금처럼 실제로 셈한 값을 넣는다. `Text`는 Cairo와 Pango로 되고, `MathTex`는 LaTeX가 있어야 한다 |
| 코드로 그리는 장면, 글자 애니메이션, 데이터 애니메이션 | Remotion (`remotion-dev/remotion`), 공식 에이전트 스킬 (`remotion-dev/skills`) | Remotion 라이선스(개인, 직원 3명 이하 회사, 비영리는 상업용까지 무료, 그 밖의 회사는 회사 라이선스) | React 컴포넌트를 프레임마다 그려 영상으로 낸다. 덮개는 `--image-format=png --pixel-format=yuva444p10le --codec=prores --prores-profile=4444`로 투명 ProRes 4444를 낸다. 투명 WebM(vp8, vp9)은 청크 경계에서 깜빡일 수 있다고 공식 문서가 적는다. 움직임은 모두 `useCurrentFrame()`과 `interpolate()`로 몬다. CSS transition과 animation, Tailwind 애니메이션 클래스는 렌더에서 깨진다. 공식 스킬은 캡션, 렌더, 오디오 시각화, Lottie, 3D, 지도 같은 장으로 나뉘어 있다. Remotion 5.0에서 라이선스가 조금 바뀐다고 예고돼 있다 |
| 타임라인 애니메이션, 글자 쪼개기, SVG 모양 바꾸기와 선 그리기 | GSAP (`greensock/GSAP`) | GreenSock 표준 무료 라이선스(상업용 무료, OSI 오픈소스 라이선스는 아님) | Webflow가 인수한 뒤 SplitText, MorphSVG, DrawSVG 같은 플러그인까지 무료다. Remotion 안에서는 `@remotion/gsap`의 `useGsapTimeline`(4.0.517부터)이 멈춘 타임라인을 지금 프레임으로 감아 준다. GSAP 자체 시계로 돌리면 렌더가 깨진다. HTML 발행 페이지에도 쓸 수 있다 |
| After Effects에서 뽑은 Lottie 움직임 얹기 | lottie-web (`airbnb/lottie-web`) | MIT | Remotion에서는 `@remotion/lottie`로 얹는다. 마지막 커밋이 2025-09라 개발이 느리다 |
| 3D 장면, 물리, 빛 번짐과 심도, 파티클 | three.js (`mrdoob/three.js`), react-three-rapier (`pmndrs/react-three-rapier`), react-postprocessing (`pmndrs/react-postprocessing`), three.quarks (`Alchemist0823/three.quarks`) | 모두 MIT | Remotion의 `@remotion/three`가 주는 `ThreeCanvas` 안에서 쓴다. React Three Fiber의 `useFrame()`은 쓰지 않고 `useCurrentFrame()`으로만 움직인다. 물리와 파티클은 제 시계로 상태를 쌓으니 프레임 번호만으로 다시 셈할 수 있게 만든다(미리 셈해 둔 위치를 프레임으로 읽는 식). GPU 없는 이 노드에서는 소프트웨어 GL로 돌아 느리다(Remotion `--gl` 옵션) |
| 3D 캐릭터, 리깅, 본격 렌더 | Blender (`blender/blender`) | GPL | `blender -b 파일.blend -P 스크립트.py`로 화면 없이 돌린다. 이 노드에는 없고, 실사 서소영 숏츠에는 쓸 자리가 드물다 |
| 기계와 개념을 등각 그림으로 설명 | anatomy (`wheresryan22/anatomy`) | MIT | 설명할 개념을 움직이는 기계로 지어 SVG와 WebGL 등각 그림 페이지를 만드는 에이전트 스킬이다. 영상이 아니라 페이지와 SVG, PNG가 나오고, 한 장에 긴 세션이 든다(README: 부품 30개 3D 점검에 15~20분). 사람과 지도는 그리지 못한다. 덮개로 쓰려면 PNG로 떠서 얹는다 |
| 물건을 분해해 보이는 짧은 영상 | anatomy-reveal (`annnguyentt/anatomy-reveal-skill`) | MIT | 물건 하나를 등각 분해 그림으로 짓고 9:16 1080x1920 MP4(3~60초) 분해 영상을 낸다. Node 20 이상, Chrome, ffmpeg, ImageMagick 7이 필요하다. 기기나 제품 이야기의 끼워 넣는 화면 후보다. 별 169개의 개인 리포라 낸 영상을 프레임으로 확인한다 |
| 변환, 자르기, 잇기, 소리 맞추기 | FFmpeg (`FFmpeg/FFmpeg`) | LGPL 2.1 이상(일부 GPL) | 이미 편집 틀의 뼈대다. 새로 들일 것은 없다 |
| 로컬 일본어 TTS 음성 합성 및 보이스 클로닝 | irodori-cpu (`nyosegawa/irodori-cpu`), 모델 Irodori-TTS v5 (`Aratako/Irodori-TTS`) | 런타임 Apache-2.0, 모델과 코덱 MIT | CPU만으로 도는 단일 실행 파일이라 GPU와 유료 API가 필요 없다. 일본어 중심이라 한국어 내레이션에는 쓰지 않는다. 레퍼런스 WAV로 보이스 클로닝을 하고 출력은 48000 Hz 모노 WAV다. AVX-512가 있는 노드에서 약 1.5배속, 없는 노드는 RTF 약 15다. 만든 음성에 자막 시각을 맞출 때는 위 whisperX 행을 쓴다. 동의 없는 실존 인물의 목소리 복제는 하지 않는다 |
| 지도 이야기 콜라주 영상(역사, 지리 해설) | 우리 공통 스킬 `map-story-collage`(예시 코드는 공용 파일) | 지도 자료 Natural Earth 퍼블릭 도메인, 글꼴 SIL OFL과 Apache | 판화풍 종이 지도 한 장을 파이썬으로 그리고 카메라 키프레임, 하프톤 오려 붙이기, 마커 잉크, 랜섬 글자를 내레이션 낱말에 맞춘다. 지도 위를 움직이는 이야기는 도구를 따로 고르지 않고 아래 스킬로 시작한다 |

```link
call: map-story-collage
when: 지도 위를 움직이는 역사나 지리 이야기 영상을 만들 때
```

로컬 일본어 음성 합성은 도구 사용법을 아래 스킬이 맡는다.

```link
call: irodori-tts
when: 무료 오픈소스 로컬 CPU TTS로 일본어 음성을 합성하거나 보이스 클로닝할 때
```

## 움직임 원칙 읽을거리

- motion-design-skill (`LottieFiles/motion-design-skill`, MIT): 타이밍, 이징, 안무, 디즈니 12원칙을 UI 움직임에 맞춘 에이전트 스킬이다. 손글씨가 튀어나오는 크기와 모션 그래픽이 나오는 순서를 정할 때 읽는다. 대상이 UI라 길이표는 영상에 그대로 옮기지 않는다.

## 싣지 않은 것

게시물에 있었지만 영상 제작에 붙일 자리가 없거나 다른 카탈로그가 이미 맡는 것이다.

| 도구 | 까닭 |
|---|---|
| Motion (`motiondivision/motion`, MIT) | 웹 UI 애니메이션 라이브러리다. 벽시계로 도는 움직임이라 프레임으로 그리는 영상 렌더에 맞지 않고, 웹 화면 쓰임은 `web-ui-motion`이 맡는다 |
| hairline (`lucasmarkes/hairline`, MIT) | 포인터에 반응하는 웹 장식용 등각 선 그림 33종이다. 게시물의 「SVG를 움직이는 선화로 바꾼다」와 달리 정해진 그림 묶음이고, 영상에 쓸 자리가 없다 |
| Tweakpane (`cocopon/tweakpane`, MIT) | 브라우저에서 값을 끌어 맞추는 조절판이다. Remotion Studio의 props 편집이 같은 일을 하고, 마지막 커밋이 2026-03이다 |

## 고르는 순서

1. 지금 틀(파이썬 덮개와 FFmpeg)로 되는지 먼저 본다. 새 도구는 틀로 어렵거나 결과가 크게 나아질 때만 들인다. 파이썬으로 되는 것(Manim, librosa, whisperX)이 Node가 드는 것(Remotion과 3D)보다 먼저다.
2. 덮개는 투명 영상으로 내고(Manim `-t` MOV, Remotion 투명 ProRes 4444), 25fps와 1080x1920으로 맞춰 조각 표의 프레임에 놓는다.
3. 파이썬 패키지는 이 노드 규칙대로 사용자 site-packages에, Node 패키지는 그 편 작업 폴더의 프로젝트에 설치한다. 설치와 렌더는 무거운 명령 runner로 돌린다.
4. 에이전트 스킬 리포(`remotion-dev/skills`, anatomy, anatomy-reveal, motion-design-skill)는 `npx skills add`로 설치하지 않는다. 워크스페이스에 스킬 사본을 두지 않는 규칙 때문이다. 필요한 SKILL.md와 참고 문서는 GitHub에서 읽고, 스크립트가 드는 것은 작업 폴더에 clone해 그 자리에서 부른다. `remotion-dev/skills`에는 LICENSE 파일이 없으니 atom에 옮겨 적지 않는다.
5. 쓴 도구, 라이선스, 효과음 출처를 노트에 적는다. 디렉터 개인 채널인 서소영 작업실 숏츠는 Remotion 개인 무료 범위다. 회사 업무에 Remotion을 쓰려면 회사 라이선스가 드니 먼저 디렉터께 여쭌다.

