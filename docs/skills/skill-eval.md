---
title: skill-eval
description: '새로 만들거나 고친 스킬을 테스트 프롬프트로 실제로 돌려 기준선과 비교 채점하고, 리뷰 뷰어로 피드백을 받아 반복 개선한다.
  「스킬 평가」, 「스킬 벤치마크」, 「테스트 케이스 돌려 보기」 요청에 사용한다.

  '
tags:
- skill
- common-skill
- skill-eval
- skill-body
- SKILL.md
source_path: skills/skill-eval
id: pub_4116fb7a9cc8
category: skill
subcategory: common
updated_at: '2026-12-01T17:30:41.641Z'
---

# skill-eval

스킬 초안을 테스트 프롬프트로 실행해 기준선과 비교 채점하고 반복 개선하는 평가 루프다. 스킬 작성 규약은 `skill-creator`가, 발동 설명 최적화는 `skill-description-tune`이 정본이다.

## 자원 위치

스크립트(`scripts/`), 리뷰 뷰어(`eval-viewer/`), 하위 에이전트 지침(`agents/`), 스키마(`references/`)는 `$AGENT_COMMON_FILES_DIR/skills/skill-creator/` 아래에 있다. 아래 상대 경로는 그 폴더 기준이다. 평가 workspace, snapshot, benchmark, feedback은 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skills/{skill-name}/` 아래에 둔다.

## 1. 테스트 케이스 작성

현실적인 사용자 요청 2~3건을 작성해 사용자 확인을 받고 `evals/evals.json`에 저장한다(assertion은 실행 중에 추가). 전체 스키마는 `references/schemas.md`를 따른다.

```json
{
  "skill_name": "example-skill",
  "evals": [
    {
      "id": 1,
      "prompt": "User's task prompt",
      "expected_output": "Description of expected result",
      "files": []
    }
  ]
}
```

## 2. 실행과 채점 파이프라인

중단 없이 연속 수행하며 `/skill-test` 등 다른 테스트 스킬은 쓰지 않는다. 결과는 `<workspace>/iteration-<N>/<eval-name>/` 아래에 단계별로 생성한다.

### Step 1: with-skill과 baseline 동시 실행

각 테스트 케이스마다 with-skill과 baseline 하위 에이전트를 같은 턴에 함께 실행한다.

- **With-skill**: 스킬 경로, 프롬프트, 입력 파일, 출력 저장 경로(`<workspace>/iteration-<N>/<eval-name>/with_skill/outputs/`)를 전달한다.
- **Baseline**:
  - 신규 스킬: 스킬 없이 같은 프롬프트 실행(`without_skill/outputs/`).
  - 기존 스킬 개선: 수정 전 스냅샷(`cp -r <skill-path> <workspace>/skill-snapshot/`)을 대상으로 실행(`old_skill/outputs/`).
- 각 케이스 디렉토리에 `eval_metadata.json`(`eval_id`, `eval_name`, `prompt`, `assertions`)을 작성한다. 프롬프트가 바뀐 iteration은 메타데이터를 새로 만든다.

### Step 2: Assertion 작성

실행 중 각 케이스의 객관적 검증 기준(assertion)을 작성해 `eval_metadata.json`과 `evals/evals.json`에 반영하고 사용자에게 설명한다. 문체나 디자인처럼 주관적 품질이 핵심인 스킬은 무리하게 assertion을 강제하지 않고 정성 평가로 둔다.

### Step 3: 타이밍 기록

각 실행 완료 알림의 `total_tokens`와 `duration_ms`는 즉시 해당 실행 폴더의 `timing.json`(`total_tokens`, `duration_ms`, `total_duration_seconds`)에 저장한다.

### Step 4: 채점, 집계, 리뷰 뷰어

1. **채점**: `agents/grader.md` 기준으로 각 실행을 평가해 `grading.json`에 저장한다. `expectations` 배열 필드는 반드시 `text`, `passed`, `evidence`를 사용한다. 기계 검증 가능한 assertion은 스크립트로 검사한다.
2. **집계**: with-skill을 baseline 앞에 배치하고 아래 명령으로 `benchmark.json`과 `benchmark.md`를 생성한다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-creator/scripts/aggregate_benchmark.py" <workspace>/iteration-<N> --skill-name <name>
```

3. **분석 패스**: `agents/analyzer.md` 기준으로 변별력 없는 assertion(항상 통과), 고분산(flaky) 케이스, 시간/토큰 비용 편차를 점검한다.
4. **리뷰 뷰어 생성**:

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-creator/eval-viewer/generate_review.py" \
  <workspace>/iteration-<N> \
  --skill-name "<name>" \
  --benchmark <workspace>/iteration-<N>/benchmark.json \
  --static <workspace>/iteration-<N>/review.html
```

- iteration 2 이상이면 `--previous-workspace <workspace>/iteration-<N-1>`을 추가한다.
- 대화형 로컬 서버가 필요하면 `--static` 없이 실행한다(headless 환경과 Claude Code 세션에서는 detached 백그라운드 서버 대신 `--static` 정적 HTML을 사용한다).
- 커스텀 HTML을 따로 만들지 않고 `generate_review.py`를 사용한다.

### Step 5: 피드백 반영

사용자가 리뷰를 제출해 저장된 `feedback.json`(`reviews[{run_id, feedback, timestamp}]`, `status`)을 읽고, 피드백이 있는 케이스를 중심으로 개선한다.

## 3. 개선 기준과 반복 루프

개선 시 다음 네 기준을 함께 점검한다.

1. **범용 일반화**: 소수 테스트 케이스에만 맞는 조건문이나 좁은 예시를 덧붙이지 말고, 다양한 입력에 작동하는 일반 원칙과 제약으로 개선한다.
2. **LEAN 간결성**: 트랜스크립트를 읽어 비생산적 단계나 불필요한 토큰 소비를 유발하는 지침을 제거한다. 배경 서사, 과거 사례, 날짜/카드 번호, 중복 설명, 일반론 부연이 본문에 남지 않았는지 점검한다.
3. **명확한 계약**: 모호한 지시는 장황한 이유 설명 대신 검증 가능한 제약 조건, 입출력 형식, 중단 경계로 정리한다.
4. **반복 코드 번들링**: 여러 테스트 실행에서 동일한 보조 스크립트를 반복 작성했다면 `scripts/`에 번들링해 본문에서 호출하게 한다.

개선 후 `iteration-<N+1>/`에 재실행하고 `--previous-workspace`로 비교 뷰어를 생성한다. 사용자 승인, 피드백 없음, 또는 추가 개선 여지가 없을 때 종료하고 최종 본문을 atom에 등록한다(`skill-creator` 「서소영 환경 규약」).

## 4. 블라인드 비교 (선택)

두 버전의 객관적 우열 비교가 필요할 때 `agents/comparator.md`와 `agents/analyzer.md` 절차로 익명 A/B 비교를 수행한다.

## 5. 설명 최적화

스킬 엔트리 `description`의 발동 정확도 개선은 `skill-description-tune` 절차를 따른다.

## 참조 파일

- `agents/grader.md`: 출력 대비 assertion 채점 지침
- `agents/comparator.md`: 두 출력의 블라인드 A/B 비교 지침
- `agents/analyzer.md`: 벤치마크와 승패 원인 분석 지침
- `references/schemas.md`: `evals.json`, `grading.json`, `benchmark.json` 스키마

