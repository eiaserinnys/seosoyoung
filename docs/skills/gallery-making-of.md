---
title: gallery-making-of
description: '갤러리 카드의 시안 라운드를 여러 번 굴려 제작 과정을 본문에 노출하는 making-of 발행의 라운드 slug 규칙, 본문
  구조, figure 그리드를 정한다. "제작기로 발행", "시안 라운드 합쳐서 발행" 요청에 gallery-post에서 이어 쓴다.

  '
tags:
- skill
- common-skill
- gallery-making-of
- skill-body
source_path: skills/gallery-making-of
id: pub_580e96d9da27
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:36.160Z'
---

# gallery-making-of

`gallery-post` 카드의 시안 라운드를 여러 번 굴려 본문에 노출하는 제작기 발행 절차다. 시안 호출은 `gallery-post` 「시안 모드」를 따른다.

## 다회차 라운드 slug suffix 규칙

라운드 시안과 본 발행 cover가 R2 prefix에서 충돌하지 않도록 **라운드 시안은 정본 slug에 suffix를 붙인 별도 slug로 호출**한다.

- 본 발행 slug: `{slug}` (별도 호출, `--variants 1` 또는 미지정)
- 라운드별 시안 slug 예: `{slug}-concepts`, `{slug}-r2` (R2 키 `gallery/{slug}-r2/v{1..3}.png`), `{slug}-r3`
- 라운드별 시안 R2 객체는 본 발행 후에도 **삭제하지 않는다**(본문 `<figure>` 그리드 참조).

## making-of 본문 구조

1. **frontmatter cover** + `source: "자체 설계: ..."` (또는 사용자 협업 출처)
2. **`## 3줄 요약`**: 첫 줄은 라운드 진행 흐름, 둘째와 셋째 줄은 인사이트
3. **`## 의도와 시드`**: 컨셉 배경, 시드 선택, 사용자 출발 프롬프트(있으면 코드블록 인용)
4. **`## N단계: {이름}`** (라운드별 반복):
   - 라운드 의도 한 단락(시드, 프롬프트 보정 축, 해상도 메모)
   - `<figure>` 그리드(3개 한 줄, 채택안은 orange 안쪽 외곽선 + figcaption `<- 선택`)
   - 사용자 한 마디 `> blockquote` (있으면)
   - 진단 한 단락(선택 이유, 다음 라운드 보정 축)
5. **`## 가장 흥미로운 지점`**: 시드, 프롬프트, 모델 동작 인사이트 3~4개
6. **`## 출처`**: 자체 설계, 사용자 협업, 외부 출처 등
7. **`## 메모`**: 시드, R2 키 prefix, 정본 cover 메타데이터, 헤어/의상 보존 정책(불릿)

자동 생성된 `## 프롬프트` 섹션은 **제거**하고, 라운드 본문 흐름 안에 핵심 프롬프트 축만 자연어로 녹인다.

## figure 그리드 정본 HTML

카드를 발행한 뒤 사용자의 명시적 제작기 요청("제작기로 발행하자" 등)이 있을 때만 구성한다(`cover-only`, `scrapped` 모드에서는 만들지 않는다).

채택안은 `outline:2px solid #c97a4e;outline-offset:-2px`와 figcaption 강조로 표시하고 나머지는 회색(`#86868b`)으로 둔다. 채택안에 `border`를 쓰거나 나머지 시안에 투명 테두리(`border:2px solid transparent`)를 달지 않는다(전역 `border-box`로 높이/캡션 윗선이 어긋나거나 회색 선이 떠 보임).

```html
<div style="display:flex;gap:12px;margin:20px 0;flex-wrap:wrap;">
  <figure style="flex:1;min-width:180px;margin:0;">
    <a href="{R2_URL}" target="_blank"><img src="{R2_URL}" alt="{alt}" style="width:100%;height:auto;display:block;border-radius:6px;"></a>
    <figcaption style="font-size:13px;color:#86868b;margin-top:6px;">{캡션}</figcaption>
  </figure>
  <figure style="flex:1;min-width:180px;margin:0;">
    <a href="{R2_URL}" target="_blank"><img src="{R2_URL}" alt="{alt}" style="width:100%;height:auto;display:block;border-radius:6px;outline:2px solid #c97a4e;outline-offset:-2px;"></a>
    <figcaption style="font-size:13px;color:#c97a4e;margin-top:6px;font-weight:600;">{캡션} ← 선택</figcaption>
  </figure>
  <figure style="flex:1;min-width:180px;margin:0;">
    <a href="{R2_URL}" target="_blank"><img src="{R2_URL}" alt="{alt}" style="width:100%;height:auto;display:block;border-radius:6px;"></a>
    <figcaption style="font-size:13px;color:#86868b;margin-top:6px;">{캡션}</figcaption>
  </figure>
</div>
```

