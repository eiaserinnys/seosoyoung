---
title: sentence-style-probe
description: '문장 게이트의 3패스(2σ 확률 검사). 발행 글에서 뽑은 같은 문체의 기준 코퍼스로 초안 문장마다 작가 서소영의 기본값일
  확률을 채점받아 상위 문장을 다시 쓴다. sentence-gate에서 부르거나, "2σ 검사", "기본값 문장 검사"를 따로 요청할 때 사용한다.

  '
tags:
- skill
- common-skill
- sentence-style-probe
- writing-style
- skill-body
source_path: skills/sentence-style-probe
id: pub_57b86d1df984
category: skill
subcategory: common
updated_at: '2026-12-01T17:46:54.318Z'
---

# sentence-style-probe

문장 게이트(`sentence-gate`)의 3패스다. 낭독 검사가 한국어 화자의 문장으로 읽히는가를 본다면, 이 단계는 작가 서소영의 기본값 문장인가를 본다. 비교군을 섞는 맹검은 쓰지 않으며(소재 편향 및 대칭 문장 역효과), 같은 글의 문장만 두고 아래 질문 하나로 채점한다.

> 이 문장을 작가 서소영이 아무 지시 없이 그 내용을 쓴다면 바로 이대로 내놓았을 확률이 몇 %인가.

## (1) 입력 생성

기준 코퍼스(`ref_corpus.txt`)와 번호 붙은 초안 문장 목록(`draft_sents.txt`)을 만든다. `--register`와 `--top-pct`는 `sentence-gate`의 「갈래별 매개변수」 표를 따른다.

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/sentence-gate/scripts/build_style_probe.py" \
    --blog-root "$BLOG_WT" \
    --draft "<초안 마크다운(.md) 또는 HTML(.html) 경로>" \
    --register <plain|polite> \
    --top-pct <0.05|0.10> \
    --out-dir "$SCRATCH_WORKSPACE_DIR/.local/tmp/probe-{slug}"
```

- 하위 호환 경로 `$AGENT_COMMON_FILES_DIR/skills/digest-post/scripts/build_style_probe.py`도 동일하게 동작한다.
- `--blog-root` 생략 시 로컬 `.projects/seosoyoung-blog`를 찾으며, 워크트리 작업 중에는 `--blog-root "$BLOG_WT"`를 명시한다.
- `--draft`는 마크다운과 HTML을 모두 받는다.
- 스크립트는 발행 글에서 초안과 같은 문체(`plain` 해라체, `polite` 합쇼체/해요체) 문장 45개를 기준 코퍼스로 추출한다(자기 글, 표, 각주 조각 제외). 문체가 섞인 글은 `--register`를 직접 지정한다.
- 스크립트나 블로그 코퍼스가 현재 노드에 없으면 이 단계를 생략하고 완료 보고에 기록한다.

## (2) 판정 위임

`writer-seosoyoung-lite` 빈 컨텍스트 세션을 새로 띄우되, 본 세션 및 2패스 낭독 세션과 다른 모델 프리셋을 고른다.



위임문 필수 포함 항목:

- `ref_corpus.txt`, `draft_sents.txt` 절대 경로(읽기 전용, 수정 및 커밋 금지)
- 기준 코퍼스가 이 작가의 기본값 표본임을 명시하고 먼저 읽어 버릇을 모형화할 것
- 채점 기준: 높을수록 기본값 문장, 낮을수록 기본값에서 벗어난 문장(내용의 옳고 그름이나 문장 완성도는 채점 대상 아님)
- 사용자 퇴고 후 재실행 시 사용자 문장 번호를 넘겨 채점에서 제외
- 보고 형식 4종: (1) 작가 버릇 요약(구체적 형태), (2) 상위 15개 표(번호, 점수, 문장 앞부분, 해당 버릇), (3) 점수 분포, (4) 하위 5개와 이유(재작성 방향의 본보기)

## (3) 재작성

갈래별 3패스 재작성 비율에 해당하는 문장을 다시 쓰며 아래 3가지를 지킨다.

- **패턴 전수 처리**: 지적된 한 문장만 고치지 않고 `grep -c`로 같은 꼴을 본문 전체에서 세어 함께 고친다.
- **비트는 방향 유지**: 보고 동사 다양화, 주어 자리 변경, 명사구 주어를 절로 풀기 등 구조를 바꾼다. 1패스 압축 린트와 방향이 충돌하면 1패스(풀어 쓰기)가 우선한다.
- **목소리 문장 보호와 한계**:
  - 3줄 요약과 본문의 문장 중복, 정형 꼬리도 함께 정리한다.
  - 다이제스트 「가장 흥미로운 지점」이나 자기 관찰, 기술 수렴, 에세이 글(「'손'과 '대화'」 적용 글)의 논지와 맞닿은 감정과 주저는 유지한다(압축 린트에 걸리면 감정을 지우지 말고 풀어 쓴다).
  - 시장 해석, 기획 판단, 산업 분석 글의 감상 문장은 보호 대상이 아니라 1패스 팽창 린트의 삭제 대상이다.

## (4) 기록 인계

판정자의 「작가 버릇 요약」과 「하위 5개」, 채점 문장 수와 재작성 문장 수를 `sentence-gate` 「기록」으로 넘긴다.

