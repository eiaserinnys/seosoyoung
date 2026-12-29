---
title: CATALOG.md
description: ''
tags:
- catalog-body
- html-design-preset
source_path: catalogs/html-design-preset/CATALOG.md
id: pub_ee1816d56706
category: catalog
subcategory: common
updated_at: '2026-12-16T19:03:00.630Z'
---

# html-design-preset (HTML 발행 페이지 디자인 시스템 3종 카탈로그)

`html-make`와 `html-publish`로 독립 HTML 보고서, 대시보드, 아키텍처 문서, 제품 랜딩 페이지를 제작할 때 선택하는 3대 정본 디자인 시스템(`Index`, `Apple`, `Astryx`)의 선택 기준과 샤드(`node_id`) 색인이다. 한 문서에는 반드시 하나의 프리셋만 적용하며(`composition: bundle`), 프리셋 간 토큰이나 컴포넌트 외형을 섞지 않는다.

## 1. 프리셋 결정 규칙

- 사용자가 `Index`, `Apple`, `Astryx` 중 하나를 명시하면 지정한 프리셋을 사용한다.
- 새 문서이고 사용자가 프리셋을 말하지 않았으면 문서 종류와 관계없이 **`Index`**다. `Apple`과 `Astryx`는 사용자가 이름을 말했을 때만 쓴다(정본은 `html-make` 「스타일 결정 정본」).
- 기존 문서의 리비전이고 재디자인 요청이 없으면 기존 문서의 프리셋(`data-design="index" | "apple" | "astryx"` 또는 `data-astryx-theme`)을 그대로 유지한다.

## 2. 프리셋별 특성 및 하위 샤드 (`node_id`)

선택한 프리셋에 해당하는 디자인 시스템 카드와 정적 HTML 샘플 카드만 `compile_subtree`로 읽어 적용한다. 세 프리셋을 한꺼번에 읽지 않는다. 「쓰는 때」 칸의 문서 성격과 괄호 안의 색과 모양은 소개일 뿐 프리셋을 고르는 근거가 아니고, 실제 값은 각 디자인 시스템 카드의 토큰 표가 정본이다.

| 프리셋 ID | 식별 속성 | 쓰는 때 | 디자인 시스템 정본 (`node_id`) | 정적 HTML 샘플 (`node_id`) |
|---|---|---|---|---|
| `index` | `data-design="index"` | 사용자가 프리셋을 말하지 않은 모든 새 문서(보고서, 아키텍처 합의안, 에세이와 긴 해설, 대시보드, 이미지 모음 포함) (흰 장부 바탕 `#FFFFFF`(다크 `#0C0D0C`) + 섹션마다 주장 한 줄과 tabular-nums 대표 수치를 세운 장부 줄, 괘선과 여백만 쓰고 그림자와 둥근 모서리 없음) | [Index 디자인 시스템](Index-%EB%94%94%EC%9E%90%EC%9D%B8-%EC%8B%9C%EC%8A%A4%ED%85%9C.md) | [Index 정적 HTML 샘플](Index-%EC%A0%95%EC%A0%81-HTML-%EC%83%98%ED%94%8C.md) |
| `apple` | `data-design="apple"` | 사용자가 Apple을 지정한 문서(제품 소개, 쇼케이스, 시각 미디어 중심 프레젠테이션 등) (`#F5F5F7` 쿨 그레이 바탕과 흰 표면 + 크기와 간격으로 세운 위계, 반투명 재질은 기능 레이어에만) | [Apple 디자인 시스템](Apple-%EB%94%94%EC%9E%90%EC%9D%B8-%EC%8B%9C%EC%8A%A4%ED%85%9C.md) | [Apple 정적 HTML 샘플](Apple-%EC%A0%95%EC%A0%81-HTML-%EC%83%98%ED%94%8C.md) |
| `astryx` | `data-design="astryx"` / `data-astryx-theme` | 사용자가 Astryx를 지정한 문서(운영 콘솔, 관제 대시보드, 메트릭 모니터링 뷰 등) | [Astryx 디자인 시스템](Astryx-%EB%94%94%EC%9E%90%EC%9D%B8-%EC%8B%9C%EC%8A%A4%ED%85%9C.md) | [Astryx 정적 HTML 샘플](Astryx-%EC%A0%95%EC%A0%81-HTML-%EC%83%98%ED%94%8C.md) |

## 3. 세 프리셋이 공유하는 불변 품질 계약

프리셋이 달라도 아래 공통 기준은 항상 지킨다(상세 절차는 `html-make` 정본 참조):
- 라이트/다크 양방향 테마 지원 및 `prefers-color-scheme` 연동
- 최소 글자 크기 13px (`html-make` 「타이포그래피」)
- 한글 `word-break: keep-all; overflow-wrap: break-word`
- ASCII 박스나 Mermaid 원문 텍스트 노출 금지 (반드시 SVG 다이어그램, 인터랙티브 컴포넌트, 구조화 테이블로 시각화)
- 시각적 직관성 우선 및 불필요한 줄글 설명 배제
- 보고서와 문서는 `html-make` 「보고서와 문서의 짜임」(문제와 맥락, 결론, 전체 구상 그림의 도입과 논문식 본문)을 따른다

