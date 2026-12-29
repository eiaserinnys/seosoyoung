---
title: skill-description-tune
description: '스킬 설명(description)이 맞는 요청에만 발동하도록 트리거 평가 질의를 만들고 최적화 루프로 설명을 고친다. 「스킬
  설명 최적화」, 「스킬이 잘 발동하지 않는다」, 「트리거 정확도」 요청에 사용한다.

  '
tags:
- skill
- common-skill
- skill-description-tune
- skill-body
- SKILL.md
source_path: skills/skill-description-tune
id: pub_f8dfcb785fe1
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:42.025Z'
---

# skill-description-tune

스킬 엔트리 `description`의 발동 정확도(적합 요청 발동, 유사 비대상 요청 미발동)를 트리거 평가 질의와 최적화 루프로 개선한다. 스크립트와 자산은 `$AGENT_COMMON_FILES_DIR/skills/skill-creator/` 기준이다. 최종 설명은 `skill-creator` 「서소영 환경 규약」의 엔트리 스키마(3줄 이내, 상시 주입 절감)를 지켜 atom 엔트리 카드에 반영한다.

## 1. 트리거 평가 질의 생성

양성(should-trigger) 8~10개, 음성(should-not-trigger) 8~10개 총 20개 질의를 JSON으로 작성한다.

```json
[
  {"query": "구체적 사용자 요청 문장", "should_trigger": true},
  {"query": "유사하지만 다른 도구/스킬 대상인 요청", "should_trigger": false}
]
```

질의 작성 기준:
- **현실성과 구체성**: 추상적 단문("PDF 추출해줘") 대신 파일 경로, 맥락, 구체 조건이 들어간 실제 사용자 요청 형태로 작성한다. 단순 1단계 요청은 모델이 스킬 없이 직접 처리하므로 스킬이 필요한 복합/전문화된 질의로 구성한다.
- **양성 커버리지**: 동일 의도의 다양한 표현(구어/문어, 스킬명 미언급, 인접 스킬과 경합하는 경계 사례)을 포함한다.
- **음성 경계(near-miss)**: 명백히 무관한 주제가 아니라, 핵심 키워드를 공유하지만 실제로는 다른 스킬이나 일반 도구가 맞는 까다로운 경계 사례로 구성한다.

## 2. 사용자 검토

`assets/eval_review.html` 템플릿의 세 플레이스홀더를 치환해 임시 HTML로 열어 사용자 검토를 받는다.

- `__EVAL_DATA_PLACEHOLDER__`: 평가 질의 JSON 배열(따옴표 없이 JS 변수 대입)
- `__SKILL_NAME_PLACEHOLDER__`: 스킬 이름
- `__SKILL_DESCRIPTION_PLACEHOLDER__`: 현재 설명

검토 완료 후 내보낸 `eval_set.json`을 워크스페이스에 저장한다.

## 3. 최적화 루프 실행

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-creator/scripts/run_loop.py" \
  --eval-set <path-to-trigger-eval.json> \
  --skill-path <path-to-skill> \
  --model <현재 세션 모델 ID> \
  --max-iterations 5 \
  --verbose
```

- 평가 세트를 train 60% / held-out test 40%로 분할하고, 각 질의를 3회 반복 측정해 최대 5회 반복 개선한다.
- 과적합 방지를 위해 train이 아닌 test 점수 기준으로 `best_description`을 선택하고 JSON으로 반환한다.
- 실행 시간이 길 수 있으므로 Bash 호출 시간 제한(`bash-timeout.md`)을 지켜 실행한다.

## 4. 결과 반영

반환된 `best_description`을 `skill-creator` 엔트리 스키마(3줄 이내, 역할/발동 조건/인접 경계 중심)에 맞게 다듬어 atom 엔트리 카드에 반영하고, 전후 설명과 평가 점수를 사용자에게 보고한다.

