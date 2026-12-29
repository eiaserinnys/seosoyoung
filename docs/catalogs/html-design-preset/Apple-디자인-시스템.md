---
title: Apple 디자인 시스템
description: ''
tags:
- skill-resource
- html-publish
- html-make
- apple
- design-system
source_path: catalogs/html-design-preset/CATALOG.md/Apple 디자인 시스템
id: pub_d1ee5b76fec2
category: catalog
subcategory: common
updated_at: '2026-09-14T00:23:20.210Z'
---

# Apple 디자인 시스템

Checked: 2026-07-19

## 정본과 적용 경계

Apple 프리셋의 정본 출발점은 다음 리포다.

- https://github.com/emilkowalski/skills/tree/main/skills/apple-design
- https://raw.githubusercontent.com/emilkowalski/skills/refs/heads/main/skills/apple-design/SKILL.md

의미를 교차 확인하는 Apple 원전:

- https://developer.apple.com/videos/play/wwdc2018/803/
- https://developer.apple.com/videos/play/wwdc2020/10175/
- https://developer.apple.com/videos/play/wwdc2026/250/

이 카드는 위 apple-design 설명을 웹 HTML에 충실히 옮기기 위한 제작 기준이다. 일반적인 “깔끔한 웹”, SaaS 대시보드, 흰 카드와 파란 버튼 조합으로 희석하지 않는다.

Apple 네이티브 프레임워크나 Apple이 배포한 공식 웹 컴포넌트·CSS라고 주장하지 않는다. 아래 색상·간격·radius·shadow 값은 단일 HTML용 웹 번역 기본값이다. 원문의 상호작용 원칙이 우선이며, 웹 보강은 명백한 브라우저 제약과 접근성 fallback에 한정한다.

Astryx 토큰, 컴포넌트, 재질을 섞지 않는다.

## 판단 원칙

1. 목적: 사용자의 시간·주의·신뢰를 쓸 가치가 있는 요소만 남긴다.
2. 주도권: 탐색과 행동의 주도권은 사용자에게 있다. 실수는 쉽게 되돌릴 수 있어야 한다.
3. 책임: 개인정보, 안전, 오용 가능성을 사용자의 이익에서 판단한다.
4. 친숙함: 같은 모습은 같은 방식으로 동작하고, 이미 학습한 공간 규칙을 지킨다.
5. 유연성: 화면, 입력 방식, 언어, 연령, 능력 차이에 적응한다.
6. 단순함: 미니멀리즘 자체가 목적이 아니라 목적에 필요한 만큼만 제공한다.
7. 완성도: 타이포그래피, 정렬, 반응, 다크 모드와 접근성까지 세부를 방치하지 않는다.
8. 기쁨: 장식으로 덧붙이는 효과가 아니라 앞선 원칙이 맞물린 결과다.

문서형 UI에서는 다음을 즉시 답할 수 있어야 한다.

- 지금 어디인가
- 어디로 갈 수 있는가
- 무엇이 가장 중요한가
- 어떻게 되돌리거나 빠져나오는가
- 다음 행동은 무엇인가

## Apple 시각 언어

### 위계

Apple 스타일은 모든 내용을 카드로 감싸는 디자인이 아니다.

- 배경, 콘텐츠, 기능성 floating chrome을 구분한다.
- 크기, weight, leading, tracking, 간격으로 먼저 위계를 만든다.
- border와 shadow는 실제 계층이 필요한 곳에만 사용한다.
- 반투명 재질은 navigation, toolbar, popover, sheet 같은 기능성 레이어에 제한한다.
- 본문 표면은 읽기 안정성을 위해 불투명하거나 충분히 두꺼운 material을 사용한다.
- 중첩 카드와 장식 badge를 남발하지 않는다.
- 한 화면의 primary action은 하나를 원칙으로 한다.

### 타이포그래피

한글 문서는 Pretendard Variable을 우선하고 Apple 계열 시스템 스택으로 폴백한다.

~~~css
--apple-font-body:
  "Pretendard Variable",
  Pretendard,
  -apple-system,
  BlinkMacSystemFont,
  system-ui,
  "Apple SD Gothic Neo",
  "Segoe UI",
  "Malgun Gothic",
  sans-serif;
~~~

기본 규칙:

- font-optical-sizing: auto
- 본문 기본 17px, 긴 읽기 본문 18px
- 표·보조 본문 15px, 설명 14px, 배지·캡션 하한 13px
- 작은 본문에 Ultralight, Thin, Light를 사용하지 않는다.
- 큰 제목은 음수 tracking과 촘촘한 leading을 사용한다.
- 본문 tracking은 0에 가깝게, leading은 넉넉하게 둔다.
- 한국어는 실제 문장으로 tracking과 줄바꿈을 확인한다.
- word-break: keep-all과 overflow-wrap: break-word를 함께 사용한다.
- 큰 제목이 두 줄이면 윗줄을 짧게, 아랫줄을 길게 만든다.

권장 scale:

| 용도 | 크기 | Weight | Line-height | Tracking |
|---|---:|---:|---:|---:|
| Display | clamp(40px, 7vw, 64px) | 700 | 1.04 | -0.03em |
| Large title | clamp(34px, 5vw, 48px) | 700 | 1.08 | -0.025em |
| Title 1 | 32px | 700 | 1.15 | -0.02em |
| Title 2 | 24px | 700 | 1.22 | -0.015em |
| Headline | 17px | 700 | 1.35 | -0.005em |
| Body | 17px | 400 | 1.53 | 0 |
| Reading | 18px | 400 | 1.65 | 0 |
| Content | 15px | 400 | 1.5 | 0 |
| Small | 14px | 500 | 1.45 | 0.005em |
| Caption | 13px | 600 | 1.4 | 0.01em |

### 웹 토큰 기본값

~~~css
:root {
  color-scheme: light;
  --apple-bg: #f5f5f7;
  --apple-surface: #ffffff;
  --apple-surface-muted: #f2f2f7;
  --apple-material: rgb(255 255 255 / 72%);
  --apple-material-thick: rgb(255 255 255 / 88%);
  --apple-label: #1d1d1f;
  --apple-label-secondary: #6e6e73;
  --apple-label-tertiary: #86868b;
  --apple-separator: rgb(0 0 0 / 12%);
  --apple-separator-strong: rgb(0 0 0 / 24%);
  --apple-accent: #0071e3;
  --apple-accent-hover: #0077ed;
  --apple-accent-soft: rgb(0 113 227 / 10%);
  --apple-focus: rgb(0 113 227 / 42%);

  --apple-space-1: 4px;
  --apple-space-2: 8px;
  --apple-space-3: 12px;
  --apple-space-4: 16px;
  --apple-space-6: 24px;
  --apple-space-8: 32px;
  --apple-space-12: 48px;
  --apple-space-16: 64px;

  --apple-radius-control: 10px;
  --apple-radius-card: 18px;
  --apple-radius-panel: 24px;
  --apple-radius-pill: 999px;

  --apple-shadow-low:
    0 1px 2px rgb(0 0 0 / 6%),
    0 4px 14px rgb(0 0 0 / 5%);
  --apple-shadow-medium: 0 12px 40px rgb(0 0 0 / 12%);
  --apple-shadow-high: 0 24px 80px rgb(0 0 0 / 20%);
  --apple-blur: 20px;
  --apple-saturation: 180%;
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --apple-bg: #000000;
  --apple-surface: #1d1d1f;
  --apple-surface-muted: #2c2c2e;
  --apple-material: rgb(28 28 30 / 72%);
  --apple-material-thick: rgb(28 28 30 / 88%);
  --apple-label: #f5f5f7;
  --apple-label-secondary: #a1a1a6;
  --apple-label-tertiary: #8e8e93;
  --apple-separator: rgb(255 255 255 / 16%);
  --apple-separator-strong: rgb(255 255 255 / 30%);
  --apple-accent: #2997ff;
  --apple-accent-hover: #40a9ff;
  --apple-accent-soft: rgb(41 151 255 / 16%);
  --apple-focus: rgb(41 151 255 / 52%);
}
~~~

이 값은 공식 Apple CSS 토큰이 아니다. 선택한 문서 안에서는 raw 값을 root token layer에만 두고 컴포넌트는 변수만 사용한다.

## Materials와 depth

재질은 장식이 아니라 기능적 계층을 설명한다.

- navigation, toolbar, popover, sheet가 콘텐츠 위에 떠 있을 때 사용한다.
- 본문 전체를 glass card로 나누지 않는다.
- 큰 surface는 작은 chip보다 두껍게 보이게 한다.
- 밝고 얇은 translucent surface를 여러 겹 쌓지 않는다.
- modal 작업은 scrim으로 배경을 뒤로 보낸다.
- 병렬 non-modal panel은 scrim 없이 위치와 재질로 구분한다.
- clear material을 장문의 텍스트 배경으로 사용하지 않는다.
- backdrop-filter는 Liquid Glass의 제한된 웹 근사일 뿐 완전한 복제가 아니다.

불투명 기본 상태를 먼저 선언하고, 지원 브라우저에서만 blur를 강화한다.

~~~css
.apple-material {
  background: var(--apple-surface);
  border: 1px solid var(--apple-separator);
}

@supports (
  (backdrop-filter: blur(1px)) or
  (-webkit-backdrop-filter: blur(1px))
) {
  .apple-material {
    background: var(--apple-material);
    backdrop-filter:
      blur(var(--apple-blur))
      saturate(var(--apple-saturation));
    -webkit-backdrop-filter:
      blur(var(--apple-blur))
      saturate(var(--apple-saturation));
  }
}
~~~

## Interaction과 motion

### 즉각적인 반응

- press feedback은 release가 아니라 pointer-down부터 시작한다.
- drag, slider, drawer는 조작 중 계속 1:1로 갱신한다.
- debounce, timer, transition 대기로 입력 반응을 늦추지 않는다.
- 상태, 완료, 경고, 오류 feedback은 원인이 된 사건과 같은 시점에 보여준다.

단순 press는 짧은 CSS transition으로 충분하다. gesture에 붙잡히는 요소는 spring 동작으로 구현한다.

### 직접 조작

- Pointer Events와 setPointerCapture()를 사용한다.
- 잡은 지점의 offset을 보존한다.
- pointer가 요소 밖으로 나가도 tracking을 유지한다.
- 최근 position과 timestamp history로 release velocity를 계산한다.
- drag 중에는 transform을 pointer와 1:1로 갱신한다.
- gesture 방향을 확정하기 전 약 10px hysteresis를 둔다.

### Interruptibility

사용자가 만질 수 있는 motion은 중간에 다시 잡고 되돌릴 수 있어야 한다.

- transition 중 input을 잠그지 않는다.
- logical target이 아니라 현재 보이는 presentation value에서 다시 시작한다.
- retarget할 때 기존 velocity를 버리지 않는다.
- gesture-driven interaction에 고정 keyframe을 사용하지 않는다.
- X와 Y의 속도가 다르면 독립 spring으로 처리한다.

### Behavior over animation

고정 duration을 재생하기보다 target이 바뀔 때 계속 반응하는 spring을 사용한다.

| Interaction | Damping ratio | Response |
|---|---:|---:|
| Move / reposition | 1.0 | 0.4s |
| Rotation | 0.8 | 0.4s |
| Drawer / sheet | 0.8 | 0.3s |

기본 UI는 damping 1.0에서 시작한다. flick, throw, drag release처럼 사용자가 momentum을 만들었을 때만 약 0.8의 bounce를 허용한다. menu와 tooltip 등장에 bounce를 붙이지 않는다. response는 고정 재생 시간이 아니라 settle 성격이다.

### Velocity handoff

release velocity를 spring의 initial velocity로 넘긴다. API가 정규화 속도를 요구하면 다음처럼 계산하되 거리 0 guard를 둔다.

~~~js
const distance = targetValue - currentValue;
const relativeVelocity =
  Math.abs(distance) < 0.001
    ? 0
    : gestureVelocity / distance;
~~~

### Momentum projection

release 위치에서 가장 가까운 점으로 즉시 snap하지 않는다. 속도로 도착 예상점을 투영하고 가장 가까운 snap point를 고른 뒤, release velocity를 spring에 함께 넘긴다.

~~~js
function project(initialVelocity, decelerationRate = 0.998) {
  const rate = Math.min(0.9999, Math.max(0, decelerationRate));
  return (initialVelocity / 1000) * rate / (1 - rate);
}

const projectedEndpoint =
  currentPosition + project(releaseVelocity);
const target = nearestSnapPoint(projectedEndpoint);
~~~

유한값 검사와 snap point 부재 처리를 한다. 0.998은 긴 일반 스크롤, 0.99는 더 빠르게 멈추는 감각이다.

### 공간 일관성

- 들어온 방향과 나가는 방향을 대칭으로 만든다.
- trigger에서 열린 popover는 같은 trigger로 돌아간다.
- transform-origin은 가능한 한 trigger와 연결한다.
- reversible transition은 경로와 easing을 대칭으로 설계한다.
- 중간 frame이 최종 상태의 방향을 암시해야 한다.

### 부드러운 경계

경계에서 즉시 멈추지 않고 진행할수록 저항이 커지는 rubber-banding을 사용한다.

~~~js
function rubberband(overshoot, dimension, constant = 0.55) {
  if (dimension <= 0) return 0;
  return (
    overshoot * dimension * constant
  ) / (
    dimension + constant * Math.abs(overshoot)
  );
}
~~~

### Frame 품질

- requestAnimationFrame을 display-synced clock으로 사용한다.
- gesture 중에는 transform과 opacity를 우선한다.
- layout read와 write를 섞어 thrashing을 만들지 않는다.
- will-change는 움직임 직전에만 붙이고 끝나면 제거한다.
- 빠른 motion은 slow motion이나 frame-by-frame으로 확인한다.
- blur나 stretch는 속도 전달에 필요한 경우에만 미세하게 사용한다.

### Multimodal feedback

visual, sound, haptic은 같은 사건을 설명해야 한다. 웹 Vibration API는 플랫폼 지원과 사용자 설정에 따라 동작하지 않을 수 있으므로 progressive enhancement로만 사용한다. 문서 이해나 완료 확인을 진동 하나에 의존하지 않는다.

## Light, dark와 접근성

- 기본은 prefers-color-scheme을 따른다.
- 사용자 선택이 있으면 data-theme="light|dark"로 override한다.
- dark는 단순 반전이 아니라 동일 위계의 재매핑이다.
- dark에서 shadow만으로 surface를 구분하지 않는다.
- separator와 material opacity를 별도 조정한다.

Reduced motion:

- spring, slide, parallax, rubber-band animation을 제거한다.
- transform press를 opacity나 color feedback으로 바꾼다.
- 짧은 cross-fade 또는 즉시 상태 전환을 쓴다.
- feedback 자체는 없애지 않는다.

Reduced transparency:

- translucent material을 불투명 surface로 바꾼다.
- blur와 saturation을 제거한다.
- 브라우저 media query 미지원에 대비해 data-reduce-transparency="true" 수동 override를 제공한다.

Increased contrast와 forced colors:

- border와 surface 대비를 강화한다.
- 색만으로 상태를 구분하지 않는다.
- forced-color-adjust: none을 특별한 이유 없이 사용하지 않는다.
- 키보드 focus-visible을 명확히 표시한다.

브라우저 fallback:

- backdrop-filter 미지원 시 불투명 surface
- 외부 font 실패 시 system font stack
- JavaScript 실패 시 읽기와 anchor navigation 유지
- 최신 CSS가 실패해도 핵심 대비와 정보가 남아야 함

## 문서 컴포넌트

Navigation:

- 읽기 중심 문서의 목차는 html-make의 「문서 목차의 배치와 스크롤」을 따른다. 제목과 소개 아래 첫 본문과 같은 높이에서 시작하고, 문서와 함께 올라오다가 상단 여백에서 sticky로 유지한다. 공통 헤더와 목차 외곽은 같은 왼쪽 기준선을 사용한다.
- 콘텐츠 위에 뜰 때만 material을 사용한다.
- 활성 항목은 색뿐 아니라 배경, weight, aria-current로 표시한다.
- 모바일 단일 컬럼에서는 sticky를 해제한다.

Surface:

- 본문은 배경 위에 직접 놓거나 큰 section 단위로 묶는다.
- 카드는 하나의 판단, 상태, 행동 단위를 담을 때만 쓴다.
- 중첩 카드는 피한다.
- interactive surface는 hover보다 press 반응을 우선한다.

Table:

- dense하고 scan 가능하게 만든다.
- 넓은 표는 wrapper 내부에서만 가로 스크롤한다.
- 과한 grid를 만들지 않는다.
- 긴 셀은 줄바꿈하고 식별자 열만 nowrap을 쓴다.
- caption과 column header를 제공한다.

Button:

- interactive height 44px 이상
- 명확한 동사 label
- pointer-down 즉시 press feedback
- commit은 pointer-up 또는 click
- icon-only button에는 accessible name 제공

Diagram:

- SVG 또는 HTML/CSS로 만든다.
- Apple semantic token을 사용한다.
- 텍스트는 13px 이상
- 방향과 공간 관계를 일관되게 유지한다.
- role="img", title, description을 제공한다.
- interaction이 있으면 키보드로도 같은 정보를 연다.

## 검수 질문

1. 입력에 pointer-down부터 반응하는가?
2. drag와 release motion 사이에 속도 단절이 없는가?
3. 움직이는 요소를 중간에 다시 잡을 수 있는가?
4. enter와 exit가 같은 공간 경로를 쓰는가?
5. material이 기능적 floating layer에만 있는가?
6. 위계가 크기뿐 아니라 weight, tracking, leading으로 만들어졌는가?
7. 13px 미만 텍스트가 없는가?
8. light와 dark에서 같은 위계가 유지되는가?
9. motion, transparency, contrast 설정에서 정보가 사라지지 않는가?
10. 고급 CSS와 JS가 실패해도 문서를 읽고 이동할 수 있는가?
11. Apple과 Astryx가 섞이지 않았는가?
12. Apple 공식 웹 컴포넌트나 공식 CSS라고 과장하지 않았는가?
