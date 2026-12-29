---
title: seedance-skin-texture
description: 'AI 인물 이미지와 영상에서 플라스틱 같은 피부를 피하고 실제 사람 피부 질감, 국소 하이라이트, 빛과 연기의 시간 연속성을
  설계하는 프롬프트를 짠다(Foyege의 6차원 피부 공식과 샷 크기별 디테일 예산). 실사풍 인물 시트와 클로즈업 영상의 피부 질감, 모공과 잔솜털,
  측면광 하이라이트 이동 프롬프트를 쓸 때 사용한다. 대사와 감정 연기는 seedance-acting-prompt, 카메라 무빙과 API 생성은
  seedance-video-gen이 맡는다.

  '
tags:
- skill
- common-skill
- seedance-skin-texture
- skill-body
source_path: skills/seedance-skin-texture
id: pub_63dbc6ca7a31
category: skill
subcategory: common
updated_at: '2026-12-05T20:13:38.047Z'
---

# seedance-skin-texture

AI 인물 시트와 동영상에서 플라스틱처럼 번들거리는 피부를 피하고, 실제 피부 질감과 빛의 시간 연속성을 설계하는 절차다. API 호출, 입력 에셋 역할, 접촉판 검증은 `seedance-video-gen`을 따른다.

```link
call: seedance-video-gen
when: 이 스킬로 피부와 조명 프롬프트를 다 짠 뒤 실제로 영상을 생성하고 검증할 때 (아직 읽지 않았으면)
```

```link
call: seedance-acting-prompt
when: 피부 질감 설계에 더해 대사, 표정 변화, 호흡과 멈춤 같은 감정 연기 타임라인까지 함께 짤 때
```

## 1. 핵심 원칙과 4단계 순차 수정

- 추상어(`8K`, `4K`, `초고화질`, `실사 피부`, `영화 질감`, `flawless skin`) 금지: 모델이 피부를 매끈하게 밀어 보정 얼굴을 만든다.
- 고해상도(2K 이상 권장)의 보정 없는 인물 시트를 먼저 완성한 뒤 영상 입력으로 쓴다.
- 서소영 숏츠의 MAGI-2 근접 컷(1080p)에서는 구역별 질감과 `never airbrushed` 같은 결 강조 문구가 주근깨와 얼룩으로 나타난다. 숏츠 피부 문구는 `seosoyoung-shorts`를 따른다.
- **4단계 순차 수정**: ① 얼굴(이목구비/정체성) -> ② 피부 질감(표면 조직/반사) -> ③ 조명 -> ④ 감정 순서로 한 번에 한 단계씩만 고친다(동시 수정 시 원인 판별 불가).

## 2. 정적 인물 템플릿: 6차원 공식의 1~4차원

피부 6차원: ① 물리적 상태 -> ② 구역별 질감 -> ③ 절제된 결점 -> ④ 하이라이트 분포 -> ⑤ 빛/표정 구동 -> ⑥ 시간 연속성. 정적 인물 시트는 1~4차원으로 완성한다.

1. **물리적 상태 (단 1개 선택)**: `natural semi-matte`, `thin sweat after exercise`, `dust and minor abrasions` 중 장면 맥락에 맞는 주 상태 하나만 고른다(상충 상태 혼용 금지).
2. **구역별 질감 (6구역 차등 배분)**:

| 구역 | 질감 설계 | 영문 구절 |
|---|---|---|
| 이마 | 작고 고운 모공, 완만한 명암 전환 | `fine pores on the forehead with smooth tonal transitions` |
| 콧방울 | 국소적으로 뚜렷한 모공, 미세 붉은기 | `slightly more visible pores and subtle redness around the nose wings` |
| 양 볼 | 균일 노이즈가 아닌 자연 입자 변화 | `natural variation in cheek skin grain rather than uniform noise` |
| 눈 아래 | 얇은 피부, 미세 잔주름, 굵은 모공 없음 | `thin, delicate under-eye texture with fine lines, no coarse pores` |
| 입술 | 세로 주름, 중앙 촉촉, 테두리 건조 | `vertical lip creases, slightly moist at the center and drier along the edges` |
| 볼 외곽/관자놀이 | 측면광에서만 반짝이는 투명 잔솜털 | `translucent fine vellus hair along brow roots, temples, and outer cheeks, catching subtle glints only under grazing light` |

3. **절제된 결점 (2~3개)**: `slight skin tone unevenness`, `subtle nasal wing redness`, `fine under-eye lines`, `faint freckles or blemishes` 중 2~3개만 선택(과장 금지).
4. **하이라이트 분포**: 작고 부서지는 국소 하이라이트는 `nasal bridge`, `upper cheekbone ridge`, `center of the lower lip`(필요 시 촉촉한 눈가)에만 한정. `cheeks`와 `jawline`은 `low reflectivity` 유지, 그림자 쪽 골격 구조 보존.

## 3. 기존 시트 보정과 사전 분리 진단

기존 시트가 있으면 새로 생성하지 않고 질감만 보정한다(예: LibTV `人像质感调节`: 표면 `颗粒质感`, 피부 `自然肤质`, 명암 `氛围强化`, 배경 융합 `自然融合`, 선명도 `标准清晰`).

영상 생성 전 결함 원인을 3가지로 분리 진단한다:
1. **정지 이미지 결함**: 부위별 질감 차이가 없거나 콧대/볼 밝기가 같으면 시트부터 수정.
2. **영상 변환 결함**: 고개 회전 시 질감 튐, 솜털 깜빡임, 이목구비 흔들림이면 4절 영상 프롬프트 수정.
3. **조명 분리 결함**: 배경과 얼굴 밝기가 따로 놀거나 회전해도 하이라이트가 고정되면 광원 방향과 빛 인과 수정.

## 4. 동적 영상 프롬프트 3계층과 샷 크기별 예산

1. **1계층 (신원 고정)**: 외모/피부 재정의 문구(`예쁜 여성, 실사 피부, 8K`) 금지. `"참고 이미지의 신원, 이목구비, 머리 모양, 의상, 피부 질감을 그대로 따른다"`만 선언한다.
2. **2계층 (빛 촉발 + 시간 연속성, 5~6차원)**: 광원 위치와 빛을 가리는 물체(창틀, 나무 그림자, 손, 머리카락)의 이동 인과를 적고 3가지 연속성을 명시한다.
   - *부착 유지*: 모공, 잔솜털, 눈썹 뿌리, 입술 주름이 얼굴 표면에 밀착해 함께 회전(고정 노이즈/소실/재생성 금지).
   - *표정 신축*: 웃거나 말할 때 눈 아래와 입꼬리 피부가 미세 압축 후 복원.
   - *광각 가시성*: 모든 모공의 상시 선명 요구 금지(가면화 방지). 부착은 연속하되 가시성은 광원/고개 각도를 따름.
3. **3계층 (초 단위 가시적 연기)**: 추상 감정어 대신 앞 문장에 가시적 동작, 뒤 문장에 그로 인한 빛/그림자 변화를 짝지어 적는다.

### 샷 크기별 디테일 예산

| 샷 크기 | 적을 범위 | 금지 사항 |
|---|---|---|
| 풀샷 (Full Shot) | 전체 피부 톤, 피부와 의상 원단 간 반사율 차이 | 모공, 잔솜털, 속눈썹 뿌리 묘사 금지 (전신 비율/얼굴 왜곡) |
| 클로즈업 (Close-up) | 6구역 모공 차이, 잔솜털, 눈 아래 조직, 입술 주름, 국소 하이라이트 이동 | 얼굴 전체 균일 기름광, 과장 주름 금지 |
| 매크로 (Macro / ECU) | 한 번에 관찰 초점 1개만 (예: 눈가 반사 1개 또는 입술 주름 1개) | 다중 미시 디테일 동시 나열 금지 |

## 5. 프롬프트 템플릿

### A. 정적 인물 템플릿 (클로즈업 시트)

```text
Chest-up portrait close-up, 85mm portrait lens, natural semi-matte adult skin.
Fine pores on the forehead, slightly more visible pores on the nose wings, and natural variation in cheek skin grain rather than uniform texture;
preserve slight skin tone unevenness, subtle redness around the nose wings, and fine under-eye lines.
Translucent, soft vellus hair along the brow roots, temples, and outer cheek contours, catching tiny glints only when grazing light passes across them.
Small, broken highlights restricted to the nasal bridge, upper cheekbone ridge, and the center of the lower lip, while both cheeks and the jawline maintain low reflectivity.
Soft side lighting forms a continuous tonal transition across the forehead, nasal bridge, and cheekbones, preserving facial bone structure on the shadow side with no airbrushed smoothing and no greasy shine.
```

### B. 동적 영상 템플릿 (Seedance 2.5 5초 클로즈업)

```text
[Layer 1 & 2: Identity Lock, Light Trigger, and Temporal Continuity]
Follow the exact facial identity, hairstyle, wardrobe, and natural semi-matte skin texture from the character reference (@Image1 / @Video1). Do not redefine her facial features.
A low-angle sunset sun sits outside the bus window to the character's rear-left, forming warm golden side-backlight. Sunlight traces a soft bright rim along her hair tips, ear edge, outer cheek contour, and shoulder, while the window frame and roadside tree shadows slowly sweep across her face in sync with the moving bus.
Small, broken highlights shift naturally across the nasal bridge, upper cheekbone ridge, moist lower eyelid margin, and center of the lower lip as her head turns, while the cheeks and jawline keep low reflectivity. Pores, fine vellus hair, brow roots, and vertical lip creases stay locked onto the moving facial surface, stretching and compressing subtly with her expression without drifting, flickering, disappearing, or regenerating.

[Layer 3: Second-by-Second Action Paired with Light Response]
- T+0.0s-2.3s: Her eyes leave the window view first and turn toward the camera before her head slowly follows; eyelids narrow slightly and lip corners form a restrained soft smile without baring teeth. Warm golden side-backlight sweeps across her outer cheek contour, briefly illuminating the translucent vellus hair and cheekbone ridge.
- T+2.3s-3.7s: She dips her chin slightly and raises her right hand to tuck a windblown strand of hair behind her ear while keeping her shoulders relaxed. As her head lowers, the upper cheekbone highlight softens; hand and hair cast a brief moving shadow across her cheek while under-eye lines and lip creases remain continuous.
- T+3.7s-5.0s: She lifts her eyes with a trace of the smile remaining and turns back toward the window on the left as her right hand lowers. Local highlights glide smoothly back along the nasal bridge and cheekbone, leaving subtle bus vibration and breathing motion.
```

## 6. 접촉판 증상별 역추적 점검표

초기 테스트는 **클로즈업 시트 1장 + 천천히 고개 돌리기 1회**만 생성해 연속성을 확인한다.

| 증상 | 수정할 단계와 조치 |
|---|---|
| 정지 프레임부터 플라스틱/밀랍 같음 | 2절: 참고 시트 블러/전체 하이라이트 제거 후 구역별 질감과 국소 하이라이트 재생성 |
| 고개 회전 시 피부 디테일 깜빡임 | 4절: 상시 선명 지시 삭제, 표면 부착+광각 가시성 명시, 동시 동작 축소 |
| 회전 순간 타인 얼굴로 변함 | 4절 1계층: 외모 재정의 문구(`예쁜 여성, 8K` 등) 삭제 |
| 풀샷에서 얼굴만 기괴하거나 비율 붕괴 | 4절 예산: 모공/솜털/속눈썹 묘사 제거, 피부 톤과 의상 반사 차이만 유지 |
| 표정은 바뀌는데 빛이 스티커처럼 고정 | 4~5절: 고개 회전, 차광 물체, 하이라이트/그림자 이동을 한 문단 인과로 연결 |

## 7. 실사 서소영 PAS 정본 레퍼런스 (`seosoyoung-canon`)

경로: `$AGENT_COMMON_FILES_DIR/skills/seosoyoung-canon/references/canonical/realistic/`

- 얼굴 정본: `pas-casual-front.png`, `modern-casual-front.png`(머리 푼 편) 및 Seedance 2.5 실사 차단 통과용 낙서 판 `*-front-doodle-heavy.png` (낙서 판은 Seedance 2.5 전용이며 MAGI-2에는 낙서 없는 정면 사용).
- `pas-casual-profile.png` / `pas-casual-profile-doodle-heavy.png`: 잔머리 모아레로 얼굴 입력에는 쓰지 않고 PAS 의상(크림 꽈배기 니트, 파란 유리구슬 머리끈, 파란 토끼 머리핀, 금색 클로버 목걸이) 참고용으로만 유지.
- 낙서 판 입력 시 1계층 필수 문구: `"The black and red marker doodles on her face in @Image1 are NOT part of her appearance: render her face completely clean"`.
- 전신 의상 레퍼런스: `pas-casual-three-view.png`(1536x1024), `pas-casual-three-view-faceless.png`(`@Image2` 입력용 얼굴 마스킹 판).

