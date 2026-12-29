---
title: motion-graphics
description: '마크다운 개요나 발표 자료를 16:9 단일 HTML 모션 슬라이드와 MP4 렌더링 가능한 모션 그래픽 영상으로 제작한다.
  "모션 그래픽 만들어", "모션 슬라이드", "움직이는 발표 자료", "HTML 모션 영상" 요청 시 사용한다. 일반 HTML 보고서와 랜딩은
  html-make, slides 서비스 덱은 slideshow-make, 세로 숏츠 편집은 shorts-edit다.

  '
tags:
- skill
- motion-graphics
- motion-slides
source_path: skills/motion-graphics
id: pub_6b80045b69c3
category: skill
subcategory: common
updated_at: '2026-12-28T16:31:43.700Z'
---

# motion-graphics

마크다운 개요나 기존 발표 자료를 16:9 단일 HTML 모션 슬라이드 및 MP4 렌더링 가능한 모션 그래픽 발표물로 제작하는 절차다. 일반 보고서와 대시보드와 랜딩 HTML은 `html-make`, slides 서비스 덱은 `slideshow-make`, 세로 1분 숏츠 편집은 `shorts-edit`를 사용한다.

## 1. 개요 정리

화면에는 개요에 적힌 숫자, 이름, 인용만 사용하며 새 숫자를 지어내지 않는다.

1. 사용자가 마크다운 개요(`.md`)를 주면 문서 앞(핵심 메시지, 청중, 목적, 분량, 숫자 기준일, Part 표, 톤 원칙)과 장별 항목(메시지, 들어갈 내용, 장표 자산, 청자가 이해할 것)이 빠짐없이 갖춰졌는지 확인한다.
2. 기존 PPT, 문서, 메모, 줄거리만 주어지면 바로 HTML을 짜지 말고 표준 마크다운 개요 파일로 먼저 정리해 사용자 확인을 받거나 핵심 누락을 보완한다.
3. 로고, 화면 캡처, 현장 사진은 개요의 `장표 자산`에 적힌 실제 파일만 사용한다.

## 2. 스타일 선정

아래 모션 슬라이드 카탈로그에서 발표 목적과 서사에 가장 맞는 스타일 **하나**를 고른다(배타 번들). 요청에 맞는 스타일 샤드가 함께 펼쳐지므로 해당 샤드의 제작 프롬프트 규칙을 그대로 따른다.

```link
pick: catalog
axis: [motion.slides]
note: 16:9 모션 슬라이드 8종 가운데 발표 목적에 맞는 스타일 하나와 전체 프롬프트를 고른다
```

수식이나 그래프 애니메이션, 3D 보조 도구, 오디오 처리 등 별도 코드 렌더 오픈소스 도구가 함께 필요할 때만 아래 카탈로그를 참고한다.

```link
pick: catalog
axis: [video.tooling]
optional: true
note: HTML 모션 슬라이드 외에 별도 코드 렌더나 오디오 처리 도구가 필요할 때만
```

## 3. 단일 HTML 제작

1. 선택한 스타일 샤드의 장면 설계, 화면, 움직임, 금지 사항, 문구 규칙을 충실히 따른다.
2. 1920x1080 반응형 무대, 발표 모드 기본 정지와 자동 재생 토글(`A`), 주소 옵션(`?s=`, `?t=`, `?auto`, `?record`, `#N`), 모바일 `pointerdown/pointerup` 터치를 모두 구현한다.
3. MP4 렌더 계약을 지원하는 스타일은 `window.renderAt(t)`, `window.DURATION`, `window.READY`를 구현하고 `setTimeout`, CSS `transition/animation`, `Date.now`, `Math.random`을 쓰지 않는다.
4. 장면 수가 많아 한 번에 출력하기 길면 HTML을 머리, 엔진, 장면 묶음별 조각 파일로 나눠 작성한 뒤 하나의 HTML 파일로 합친다.
5. 결과 파일은 `.local/artifacts/motion-graphics/<슬러그>/` 또는 사용자가 지정한 경로에 저장한다.

## 4. Playwright 시각 검수와 수치 수정

1. Playwright로 1920x1080에서 `renderAt(t)`(또는 `?t=` / 장면 이동)를 호출해 장면마다 완성 정지 프레임과 전환 중간 프레임(25%, 50%, 75%)을 캡처해 눈으로 직접 확인한다.
2. 발표 모드에서 정지 프레임이 덜 나타나거나 이미 빠지기 시작한 상태가 아닌지, 글자 겹침과 잘림이 없는지, 다음/이전/클릭/`A` 토글과 모바일 가로 화면 터치 및 스와이프가 정상 동작하는지 확인한다.
3. 고칠 점은 「더 크게」, 「더 빠르게」 같은 형용사 대신 장면 번호, 초, 픽셀, 감쇠, 배율 같은 숫자로 적어 2~4회 수정하고 재캡처한다. 임시 캡처 파일은 검수 종료 후 정리한다.

## 5. 공유 또는 MP4 렌더링

- 링크로 공유해야 하면 `html-publish`로 발행한다(비공개 또는 공개 여부는 요청 기준).



- MP4 파일이 필요하고 선택한 스타일이 결정론적 렌더 계약을 지원하면, Playwright Chromium으로 `?record`를 1920x1080에서 열어 `window.renderAt(t)` 프레임 PNG를 FFmpeg(`libx264`, `yuv420p`, `-crf 18`, `+faststart`)로 파이프해 MP4를 생성한다. 3D 스타일은 소프트웨어 렌더링 폴백 없이 GPU 가속을 확인하고, `particle`처럼 렌더 계약이 없는 스타일은 `?record` 화면 녹화로 안내한다.

## 금지

- 개요에 없는 숫자, 인용, 제품 기능 지어내기
- 서로 다른 모션 슬라이드 스타일을 한 파일에 뒤섞기
- MP4 지원 스타일에서 `setTimeout`, CSS `animation/transition`, `Date.now`, `Math.random`으로 비결정론적 움직임 구현하기
- 캡처 시각 확인 없이 제작 완료 보고하기

## 완료 보고

1. 선택한 스타일과 선정 까닭
2. 저장한 HTML(및 MP4) 파일 경로와 재생 조작 요약
3. Playwright 시각 검수 결과(확인한 장면과 수정 횟수, 미확인 범위)
4. URL로 발행했다면 주소와 공개 여부

