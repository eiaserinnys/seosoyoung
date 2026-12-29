---
title: teardown
description: '단일 순수 수학 함수(기구학 솔버) 하나로 3D 절차적 메쉬(투명 투시, 단면 절개, 축 방향 폭발 분해, 하위 부품 격리),
  3D 투영 인출선, 실시간 2D 맞물림 도면과 위상 공간 차트, 자율 오퍼레이터 투어를 구동하는 인터랙티브 3D 기구학 분해 시뮬레이터 HTML을
  제작한다. "3D 분해 시뮬레이터", "기구학 시뮬레이터", "단면 및 폭발 분해 뷰", "teardown", "기계 작동 원리 3D 시각화"
  요청 시 사용한다.

  '
tags: []
source_path: skills/teardown
id: pub_75e2d49621a2
category: skill
subcategory: common
updated_at: '2026-12-26T13:39:49.699Z'
---

# teardown

단일 순수 수학 함수(기구학 솔버) 하나로 3D 절차적 메쉬(투명 X-Ray, 단면 절개, 축 방향 폭발 분해, 하위 부품 격리), 3D 투영 인출선 배지, 실시간 2D 맞물림 도면과 위상 공간 차트, 자율 오퍼레이터 투어를 오차 없이 동기화하는 단일 HTML 반응형 3D 기구학 분해 시뮬레이터를 제작한다.

## 쓰는 곳과 쓰지 않는 곳

- **쓴다**: 기계 장치, 기어 트레인, 이스케이프먼트, 엔진, 랜딩 기어, 링크 기구, 유압/공압 밸브, 하드웨어의 작동 원리를 직접 분해/절개/관찰하는 인터랙티브 3D 워크벤치 HTML.
- **쓰지 않는다**: 2D 인터랙티브 분기 흐름(`html-diagram`), 정적 흐름도/차트(`diagram-autolayout`), 단순 설명 리포트(`html-make`).

```link
call: diagram-autolayout
when: 3D 기구학 시뮬레이터가 아니라 정적 흐름도, 시퀀스, ER, 차트만 필요할 때
```

참고 정본: 원본 아키텍처 [elvarofficial/teardown](https://github.com/elvarofficial/teardown). 빌드 도구, 오프라인 오디오, `1600x900` 고정 픽셀(`overflow: hidden`), `6px` 초소형 라벨, 캔버스 위 플로팅 버튼 없이 브라우저에서 바로 열리는 반응형 단일 HTML로 만든다.

## 디자인 프리셋과 색 및 조명 연동

문서 바깥 골격(헤더, 섹션 장부, 표, 코드 블록, 푸터)은 `html-make`의 프리셋(`Index` 기본, `Apple`, `Astryx`)을 따른다. 선택한 프리셋만 읽는다.

```link
include: html-design-preset
```

```link
call: html-make
when: 문서 전체의 타이포그래피, 목차, 반응형 여백과 프리셋 공통 품질 규칙을 확인할 때
```

3D 무대 배색과 광원 원칙:
1. **라이트/다크 동기화**: 라이트 모드 기본 무대는 따뜻한 알라바스터(`#F6F4EF`), 다크 모드 전환 시 Three.js `scene.background`(`#111318`), `GridHelper`, 2D SVG 변수를 동시 갱신한다.
2. **단일 기능적 강조색**: 기어, 브리지, 하우징은 차분한 금속 톤(황동 `#C8A25A`, 브러시드 스틸 `#8A95A5`, 블루 스틸 `#3B6E8C`)으로 억제하고, 에너지를 전달하거나 잠금/충격을 수행하는 핵심 작동 부위 한 곳(예: 루비 팔레트 스톤 `#C9243F`)에만 고채도 강조색을 쓴다.
3. 새 금속 팔레트나 3점 조명 배치가 필요하면 아래 카탈로그를 참조한다.

```link
pick: catalog
axis: [color.palette]
optional: true
note: 3D 기계 부품과 단면 강조에 새로운 5색 팔레트가 필요할 때만
```

```link
pick: catalog
axis: [light.setup]
optional: true
note: 3D 스튜디오의 주광, 보조광, 림라이트 각도와 질감을 설계할 때만
```

## 5계층 아키텍처

단일 HTML 안에서 아래 5계층을 순서대로 분리 작성한다.

| 계층 | 핵심 함수/객체 | 불변 규칙 |
|---|---|---|
| 1. 기구학 코어 (`Kinematics`) | `solveMechanism(u, params)` | **Three.js 의존성 0.** 단일 스칼라 입력 `u`와 실제 물리 치수(`SPEC`: 잇수 $Z$, 모듈 $m$, $R=mZ/2$, 감속비 등)만 받아 모든 부품의 회전각, 변위, 접촉 상태, 위상 궤적을 순수 함수로 반환. 3D/2D/HUD/오디오는 이 반환값 하나만 읽고 별도 키프레임 금지. 간섭은 카메라 각도로 가리지 않고 피치 거리/`phaseOffset`으로 수정 |
| 2. 절차적 3D 스테이지 (`Stage3D`) | `buildMechanism3D(scene)` | 외부 `.glb` 없이 `THREE.Shape`/`path.absarc` + `ExtrudeGeometry`, `LatheGeometry`, `CatmullRomCurve3` + `TubeGeometry`, `InstancedMesh`로 조형. 아래 4대 분해 모드 지원 |
| 3. 3D 투영 인출선 (`ProjectHUD`) | `projectWorldToStage(v3)` | 매 프레임 부품 월드 기준점(`anchor.clone().applyMatrix4(group.matrixWorld)`)을 `v.project(camera)`로 NDC 변환 후 스테이지 픽셀 좌표로 매핑해 SVG `<polyline>` 지시선과 HTML 콜아웃 배지 갱신 |
| 4. 2D 동기화 콘솔 (`Console2D`) | `update2DConsole(state)` | 동일 `state`로 정투영 실시간 2D 맞물림/단면 SVG 도면과 위상 공간($\theta$ 대 $\omega$) 루프 차트(임펄스 구간 밴드 포함)를 매 프레임 갱신 |
| 5. 오퍼레이터 투어 (`AutoTour`) | `TOUR_SCRIPT`, `takeOver()` | 진입 시 격리, 단면 절개, 폭발 분해, 카메라 시점을 자동 순회(`AUTO TOUR 구동 중 (클릭 시 수동 전환)` 배지). 포인터/휠/키보드/버튼 입력 즉시 `takeOver()`로 100% 수동 전환 |

### 핵심 인터페이스 스니펫

```js
// 1) Three.js 의존 없는 순수 기구학 솔버
export function solveMechanism(timeSec, params = { rateScale: 1.0, windPct: 85 }) {
  // SPEC 상수(잇수, 감속비, 스트로크)로부터 각도, 위상, 접촉 상태 계산
  return { timeSec, thetaDeg, omegaRad, forkDeg, escapeAngle, gearAngles, phaseState, activeTooth, halfBeatIndex };
}

// 3) 3D -> 2D 스테이지 투영
export function projectWorldToStage(worldVec3, camera, stageWidth, stageHeight) {
  const v = worldVec3.clone().project(camera);
  if (v.z > 1.0 || v.z < -1.0) return null;
  return { x: (v.x * 0.5 + 0.5) * stageWidth, y: (-v.y * 0.5 + 0.5) * stageHeight };
}
```

### 반응형 워크벤치, 4대 분해 모드, 오디오

- **레이아웃(`ui-design.md` 준수)**: 데스크톱(`@media (min-width: 1080px)`)은 좌측 3D 뷰포트+`.stage-toolbar`(`minmax(0, 1.55fr)`), 우측 2D 콘솔(`minmax(340px, 1fr)`) 2열. 모바일은 1열 적층, 페이지 전체 세로 스크롤바 유지.
- **캔버스 외부 컨트롤 독(`.stage-toolbar`)**: 3D 캔버스 위에는 좌상단 최소 수치 HUD와 3D 투영 인출선만 올리고, 분해 모드(`SOLID`, `GLASS`, `SECTION`, `EXPLODE`), 카메라 프리셋(`3/4 ISO`, `TOP PLAN`, `SIDE CUT`, `ESCAPEMENT`), 하위 부품 격리(`ALL`, `01`~`05`), 분해/단면 슬라이더는 캔버스 아래 `.stage-toolbar`에 둔다.
- **최소 글자 13px(`0.8125rem`)**: DOM, 투영 배지, 2D SVG `<text>` 모두 실제 렌더링 13px 이상(SVG `viewBox` 가로 폭을 렌더링 폭 `360`~`440`에 맞추고 `font-size="13"` 이상).
- **4대 분해 모드**:
  - `GLASS`: 외함 재질 `transparent = true`, `opacity = 0.22`, `depthWrite = false`.
  - `SECTION`: `renderer.localClippingEnabled = true`, 전역 `THREE.Plane`을 하우징/커버 `clippingPlanes`에 연결해 슬라이더로 실시간 절개.
  - `EXPLODE`: 하위 어셈블리별 `explodeVec`을 `group.position.lerpVectors(basePos, explodedPos, explodeProgress)`로 이동(회전/인출선 추적 유지).
  - `ISOLATE`: 비선택 어셈블리 `opacity = 0.14` 유령화 + 카메라 `position`/`OrbitControls.target` 감쇠 이동.
- **오디오**: 외부 `.wav` 없이 Web Audio API(`AudioContext` + `BiquadFilterNode` 밴드패스 임펄스 합성). 기본 `OFF`, 사용자 토글 시 `halfBeatIndex` 전환에 동기화.

## WebGL 및 Three.js 6대 렌더링 함정과 해법

| 번호 | 함정 | 원인 | 필수 해법 |
|---|---|---|---|
| 1 | Canvas 2D/WebGL 컨텍스트 잠금 | `WebGLRenderer` 전에 같은 `<canvas>`에 `getContext('2d')` 호출 시 2D 영구 잠금 | `WebGLRenderer`를 먼저 생성; 2D 폴백은 `catch` 실패 후에만 초기화 |
| 2 | Windows ANGLE `smoothstep` 역전 | GLSL `smoothstep(a, b, x)`에서 `a > b`는 D3D/ANGLE에서 `0` 반환 | 항상 `a < b` 유지, 역전은 `1.0 - smoothstep(b, a, x)` |
| 3 | `ShadowMaterial` 바닥 Z-파이팅 | 바닥면($y=0$)과 그림자 평면 깊이 충돌 | `polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2` |
| 4 | 대칭 복제 쿼드 후면 컬링 | `scale.x = -1` 등 미러링으로 정점 와인딩 반전 | 대칭 복제 메쉬와 절개 단면 인근 부품에 `side: THREE.DoubleSide` |
| 5 | 금속 백화 및 NaN 블룸 | 저각 조명 `roughness < 0.2` 또는 음수 밑 `pow(x, y)`의 NaN 오염 | 넓은 금속은 `roughness >= 0.45`, `envMapIntensity <= 0.65`, 셰이더 `pow(max(x, 0.0), y)` |
| 6 | 단면 절개 시 GTAO 유령 잔상 | `GTAOPass` 법선 패스(`normalMaterial`)에 클리핑 평면 미전달 | `SECTION` 모드에서 `normalMaterial.clippingPlanes` 동기화 또는 AO 비활성화 |

## 제작, 검증, 발행 절차

1. 대상 기계 물리 치수로 `SPEC`과 `solveMechanism`을 작성하고 주요 위상을 검산한다.
2. 프리셋 골격 안에 좌측 3D 스테이지+`.stage-toolbar`, 우측 2D 도면+위상 차트, 4대 분해 모드, `TOUR_SCRIPT`+`takeOver()`를 구현한다.
3. 기법 해설 리포트면 하단에 복사 버튼 포함 위임 프롬프트 템플릿과 코어 코드 장부(`.code-ledger`)를 둔다.
4. **Playwright 실측 검증**(소프트웨어 렌더링 금지. `node-model-selection`의 GPU 작업 기준에 따라 하드웨어 GPU 노드나 원격 GPU 파드):
   - 콘솔 오류/페이지 예외 `0건`
   - 데스크톱(`1440x900`) 및 모바일(`375x812`) 가로 스크롤 `0건`
   - DOM, 3D 투영 배지, 2D SVG `<text>` 모두 렌더링 크기 `13px 이상`
   - `EXPLODE`, `SECTION`, `GLASS`, `ISOLATE` 조작 시 3D 상태/카메라 전환 및 `takeOver()` 동작 확인
5. `html-publish`로 발행한다(조작 3D 시뮬레이터 본체 공개 문서는 `--lab --lab-kind "3D 시뮬레이터" --lab-shelf experiment`로 서재 실험실 등록 가능).



