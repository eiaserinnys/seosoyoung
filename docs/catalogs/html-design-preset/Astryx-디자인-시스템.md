---
title: Astryx 디자인 시스템
description: ''
tags:
- skill-resource
- html-publish
- astryx
source_path: catalogs/html-design-preset/CATALOG.md/Astryx 디자인 시스템
id: pub_12e588e10a61
category: catalog
subcategory: common
updated_at: '2026-10-22T07:23:31.778Z'
---

# Astryx 디자인 시스템

Checked: 2026-07-08

Official sources:

- https://astryx.atmeta.com/
- https://astryx.atmeta.com/docs/getting-started
- https://astryx.atmeta.com/docs/working-with-ai
- https://astryx.atmeta.com/docs/principles
- https://astryx.atmeta.com/docs/styling
- https://astryx.atmeta.com/docs/styling-libraries
- https://astryx.atmeta.com/docs/tokens
- https://astryx.atmeta.com/themes
- https://astryx.atmeta.com/templates

## 핵심 규칙

Astryx 프리셋(`data-design="astryx"`)으로 제작하고 발행하는 HTML은 Astryx를 디자인 언어로 삼는다(새 문서의 기본 프리셋은 Index다). 컴포넌트 구조, 의미론적 토큰, theme attribute, 절제된 정보 밀도, 접근성을 우선한다.

## React 또는 앱 작업

React 앱이나 빌드 가능한 프론트엔드에서는 정적 CSS를 베끼지 말고 실제 Astryx 패키지와 문서를 사용한다.

```bash
npx astryx init --features agents --agent codex
npx astryx template list
npx astryx component button
npx astryx docs tokens
npx astryx docs styling
```

Astryx `Theme` provider와 패키지 CSS를 앱 entry에 연결하고, raw `div`/`style={{}}`/magic value 대신 Astryx 컴포넌트와 토큰을 쓴다.

## 정적 HTML 보고서

발행 보고서는 단일 HTML 파일인 경우가 많다. 이때는 실제 Astryx runtime을 사용한다고 주장하지 말고, `Astryx 정적 HTML 샘플` 카드의 호환 패턴을 사용한다.

- 문서 루트에서 Astryx 호환 토큰 레이어를 한 번 선언한다.
- 본문 CSS는 token variable만 사용한다.
- `data-theme`와 `data-astryx-theme`를 루트에 둔다.
- surface, table, badge, button, navigation 구조를 Astryx식으로 만든다.
- 보고서는 landing page가 아니라 도구이므로 dense하고 scan 가능해야 한다.

샘플의 token value는 standalone report용 실용 기본값이며, 공식 Astryx theme export 전체가 아니다. Raw color, spacing, radius, shadow 값은 root token 선언에만 허용한다.

## 다이어그램

flow, tree, architecture map, state machine, sequence가 필요하면 SVG 또는 HTML/CSS로 그린다. 색상, 선, label, surface는 Astryx 토큰을 사용하고 light/dark 양쪽에서 읽혀야 한다. ASCII art, Mermaid source text, indentation-only diagram을 코드블록으로 넣지 않는다.
