---
title: skill-registry-review
description: '스킬과 카탈로그 레지스트리를 린트로 전수 검사하고, 지난 검토와 비교해 새로 생긴 문제(node_id 직접 참조, 복사된
  절, 끊긴 uses, 엔트리와 본문 어긋남)를 고친 뒤 전후 연결 그래프를 발행한다. 주간 정기 검토와 「스킬 린트」, 「스킬 구조 점검」, 「레지스트리
  리팩터링」 요청에 사용한다.

  '
tags:
- skill
- common-skill
- skill-registry-review
- skill-body
- SKILL.md
source_path: skills/skill-registry-review
id: pub_6b08c0e6ba84
category: skill
subcategory: common
updated_at: '2026-12-17T00:54:00.856Z'
---

# skill-registry-review

레지스트리 린트로 스킬과 카탈로그 전체를 검사하고 지난 검토 대비 신규 문제를 수정한 뒤 전후 연결 그래프를 발행한다. 주간 정기 검토와 수시 점검에 사용한다.

## 0. 준비

- 실행 노드는 `hub-node`다(개인 atom과 운영 공통 파일 위치). 다른 노드에서 받았으면 `hub-node` 세션에 위임한다.
- 작업 폴더 `$OUT`은 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skill-registry/<YYYY-MM-DD>/`, 직전 검토 `$PREV`는 같은 상위 폴더의 최신 날짜 폴더다.
- 텍스트 비교와 atom 조회만 수행하므로 heavy runner 없이 실행한다.

## 1. 측정

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/registry_cycle.py" measure --out "$OUT"
```

`--out`을 빼면 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/skill-registry/<오늘>/`을 쓰고, 이전 날짜 폴더는 스스로 찾는다(`--prev PREV`로 지정 가능). 린트 오류가 있어도 사슬은 끝까지 간다.

- 오류(E001~E010)를 최우선으로 고친다.
- `--delta`로 직전 검토 이후 새로 생긴 경고와 추가/삭제된 스킬, 카탈로그를 확인한다. 이번 검토 수정 대상은 신규 발생분이다.

## 2. 처리 기준

| 코드 | 처리 |
| --- | --- |
| E001~E010 | 즉시 수정. 링크 블록 오류(E007 없는 대상, E008 없거나 모호한 절, E009 카탈로그 없는 축)는 바뀐 이름, 절 제목, 축에 맞춘다 |
| W101 node_id 직접 참조 | 이름으로 치환. 이름 옆 괄호 주소는 `autofix-idref`로 제거하고 문장 수정이 필요한 곳은 수동 편집 |
| W102 본문에 없는 uses | 본문에서 이름을 부르게 고치거나 `uses`에서 제거 |
| W103 복사된 절 | 정본 한 곳을 정하고 나머지는 이름으로 참조. 고유 값만 남긴다. 대상과 경로가 다른 짝 절차는 유지 가능 |
| W104 15,000자 초과 | 배경 설명, 사고 경위, 날짜/카드 번호, 취소선 이력, 복수 예시를 걷어 LEAN 기준으로 압축하고, 재참조가 꼭 필요한 설계 근거만 `rules-rationale`로, 실수 사례는 mistake-record로 분리한다. 그래도 크거나 역할이 둘이면 사용자 승인 후 아래 리팩터링 스킬로 분할한다 |
| W105 카탈로그 cue 어긋남 | 엔트리 `sample_cues`를 본문에 맞춘다 |
| W106 없는 공통 파일 | 실제 경로로 수정하거나 파일 복구. 런타임 생성 경로면 엔트리에 `lint_ignore: [W106]`과 사유 기재 |
| W108 본문 노드의 자식 카드 | `load_skill`은 본문 노드만 읽으므로 자식 내용을 본문 끝 절로 합치고 자식 카드 삭제 |
| W109 카탈로그 중복 블록 | 해당 카탈로그 블록을 하나로 통합(상시 `include` 1개 또는 선택 `pick` 1개) |
| W107 카탈로그를 가리키는 call | 상시 사용은 `include`, 선택은 `pick` 블록으로 변경 |
| I201 블록과 uses에 없는 언급 | 신규 언급 중 실제 호출과 카탈로그 참조만 `call`, `include`, `pick` 블록으로 변환. 블록 배치가 어려운 위임만 `uses`에 추가 |
| I203 블록과 겹치는 uses | `uses`에서 제거 |
| I202 쓰이지 않는 스킬 | 신규 항목만 검토. 호출부 `call` 누락이면 보충하고 미사용이면 폐기 후보로 질문에 올린다 |

- 신규 스킬과 카탈로그는 엔트리 스키마와 LEAN 작성 기준(`skill-creator` 「서소영 환경 규약」, `catalog-creator`) 준수 여부도 확인한다.
- 오래 남은 구조 과제(W104, 짝 절차)는 고치지 않고 보고에만 남긴다. `lint_ignore` 항목은 「무시 N개」로만 집계한다.
- 1회 수정 상한은 본문 20장이다. 초과 시 오류, W101, W103 순으로 처리하고 나머지는 다음 검토로 넘긴다.

## 3. 수정

본문은 재타이핑하지 않고 파일로 덤프해 편집한 뒤 스냅샷 일치 확인 후 기록한다.

```bash
E="$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/atom_card_edit.py"
python3 "$E" dump --dir "$OUT/edit" --registry "$OUT/before-registry.json" <이름>...
python3 "$E" autofix-idref --dir "$OUT/edit" --registry "$OUT/before-registry.json"
python3 "$E" diff --dir "$OUT/edit"
python3 "$E" push --dir "$OUT/edit"            # 미리보기
python3 "$E" push --dir "$OUT/edit" --write    # 스냅샷 대조 뒤 기록 및 재조회 검증
```

- 옛 별칭은 정식 이름으로 바꾸고 조사를 맞춘다. 자산 폴더 경로는 바꾸지 않는다.
- `uses` 일괄 반영은 `skill_lint.py --apply-uses MAP.yaml` 미리보기 후 `--write`로 기록한다.
- 스킬 분할, 복사 절 정본 통합, 정적 참조 카탈로그 분리처럼 신규 노드를 만들고 여러 스킬 블록을 재연결하는 작업은 수동 편집 대신 아래 스킬을 사용한다.

```link
call: skill-refactor
when: 승인된 스킬 나누기나 묶음 정리를 할 때
```

## 4. 재측정과 그래프 발행

```bash
python3 "$AGENT_COMMON_FILES_DIR/skills/skill-registry-review/scripts/registry_cycle.py" publish --out "$OUT"   # [--prev PREV] [--today YYYY-MM-DD]
```

마지막에 찍는 세 줄은 차례로 페이지 HTML 경로, OG 주소, `after-report.md` 경로다. HTML과 OG 주소는 아래 `html-publish` 발행과 OG 확인에, `after-report.md`는 5절 증거에 쓴다.

- 수정 사항이 없으면 「전」은 `$PREV/after-registry.json`(전 날짜는 `$PREV` 날짜), 「후」는 이번 레지스트리로 그린다. 수정했으면 「전」은 이번 `before-registry.json`이고 양쪽 날짜 모두 오늘이다.
- OG 파일명에 날짜를 포함해야(같은 날 재발행 시 `og-<오늘>-r<번호>.png`) 캐시 충돌을 피한다.
- 페이지는 `html-publish`로 `/d/<REPORT_SLUG>`에 새 리비전으로 발행하고 OG까지 확인한다. 데이터만 바뀐 경우 화면 검수는 생략하고, 템플릿을 수정한 경우에만 세라피엘 검수를 받는다.

## 5. 보고

- 정기 실행이면 카드를 만들어 확인 항목에 결과를 달고 `card-work` 「정기 작업 카드는 담당이 완료한다」 절차로 완료한다. 결과 한 줄은 「경고 N에서 M, 고친 스킬 K개」 형식으로 쓰고 그래프 페이지와 `after-report.md`를 증거로 첨부한다.
- 사용자 판단이 필요한 항목(큰 스킬 분할, 통합/폐기)은 `ask_card_question` 1회로 묶어 묻는다.

