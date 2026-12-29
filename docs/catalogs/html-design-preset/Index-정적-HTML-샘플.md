---
title: Index 정적 HTML 샘플
description: ''
tags:
- skill-resource
- html-publish
- html-make
- index
- sample
source_path: catalogs/html-design-preset/CATALOG.md/Index 정적 HTML 샘플
id: pub_f1bfef139f81
category: catalog
subcategory: common
updated_at: '2026-12-28T14:48:40.312Z'
---

# Index 정적 HTML 샘플

Index 디자인 시스템(`data-design="index"`)을 그대로 구현한 단일 파일 범용 정적 HTML 레퍼런스 샘플입니다 (`r11`, `SHA-256: 4d561fb620efdb72f7888efe8f06ce4d3cd15616b65336e97fd58d8b191f6fc2`).

- **성격**: 목차가 곧 요약인 장부형 문서. 섹션마다 결론 한 문장(주장)과 대표 수치 하나를 장부 줄로 세우고, 휠과 터치 드래그 스크롤로 내려가면 펼침선(70%)을 지나는 줄이 차례로 펼쳐집니다.
- **포함 요소**: 분류와 테마 토글 머리줄, 제목과 리드 마지막 줄 기준선 정렬, 스크롤 펼침 장부(`<details class="index-item">`), 둘째 섹션 끝의 2칸 수치 장부(`.summary-stats`, 어느 섹션이든 본문 맨 앞에 두지 않는다), 가로 스크롤 및 첫 열 고정 비교 표(`.table-scroll`), 데스크톱 920px SVG 막대 그림과 좁은 화면용 범례형 막대(`.response-figure`), 매달린 표시 목록(`ul.content-list`, `ol.recommendations`), 라이트/다크 토큰 및 접근성/인쇄/줄인 움직임 처리, 포인터 기기용 페이지 스크롤바(12px 홈, 1px 괘선, 각진 썸).

```html
<!doctype html>
<html lang="ko" data-design="index">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <title>Index 프리셋 샘플</title>
  <meta name="description" content="Index 프리셋으로 만든 주간 점검 보고 예시">
  <meta name="robots" content="noindex, nofollow">
  <meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0C0D0C" media="(prefers-color-scheme: dark)">

  <meta property="og:type" content="article">
  <meta property="og:locale" content="ko_KR">
  <meta property="og:title" content="결제 지연은 풀렸고, 남은 것은 알림 누락이다">
  <meta property="og:description" content="Index 프리셋으로 만든 주간 점검 보고 예시">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="결제 지연은 풀렸고, 남은 것은 알림 누락이다">
  <meta name="twitter:description" content="Index 프리셋으로 만든 주간 점검 보고 예시">

  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&display=swap">
  <style>
    :root {
      color-scheme: light;
      --bg: #FFFFFF;
      --bg-2: #F5F5F3;
      --ink: #0F0F0F;
      --ink-2: #5C5C5C;
      --ink-3: #9A9A9A;
      --rule: #E4E4E1;
      --rule-strong: #0F0F0F;
      --accent: #0B7A4B;
      --accent-soft: rgb(11 122 75 / 8%);
      --accent-press: rgb(11 122 75 / 14%);
      --focus: #0B7A4B;
      --scrollbar-size: 12px;
      --scrollbar-thumb: #8A8A8A;
      --scrollbar-thumb-hover: var(--ink-2);
      --scrollbar-thumb-active: var(--accent);
      --scrollbar-thumb-min: 48px;
      --scrollbar-inset-block: 3px;
      --scrollbar-inset-start: 4px;
      --scrollbar-inset-end: 2px;
      --scrollbar-inset-start-hover: 3px;
      --scrollbar-inset-end-hover: 1px;
      --font-body: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, "Apple SD Gothic Neo", "Segoe UI", "Malgun Gothic", sans-serif;
      --font-mono: "IBM Plex Mono", ui-monospace, monospace;
      --zero: 0px;
      --line: 1px;
      --line-strong: 2px;
      --icon-size: 20px;
      --icon-stroke: 1.5px;
      --topline-height: 64px;
      --hero-index-gap: 40px;
      --summary-metric-offset: -12px;
      --tablet-number-column: 64px;
      --tablet-metric-column: 180px;
      --tablet-metric-gap: 16px;
      --table-fade-size: 32px;
      --table-sticky-fade: 16px;
      --hatch-size: 4px;
      --swatch-size: 12px;
      --chart-fixed-width: 920px;
      --chart-label-size: 14px;
      --mask-opaque: #000;
      --mask-clear: transparent;
      --space-1: 8px;
      --space-2: 16px;
      --space-3: 24px;
      --space-4: 32px;
      --space-5: 48px;
      --space-6: 64px;
      --space-7: 96px;
      --meta-gap: 16px;
      --label-gap: 4px;
      --marker-align: 0.8em;
      --title-tracking: -0.035em;
      --claim-tracking: -0.015em;
      --subheading-tracking: -0.02em;
      --eyebrow-tracking: 0.04em;
      --stat-tracking: 0.04em;
      --table-tracking: 0.03em;
      --unit-offset: 0.08em;
      --unit-scale: 0.4em;
      --lead-max: 760px;
      --ruled-block-gap-extra: calc(var(--space-6) - var(--space-3));
      --focus-outline-offset: 2px;
      --container-max: 1280px;
      --page-gutter: 48px;
      --mobile-gutter: 20px;
      --title-size: clamp(40px, 3.9vw, 56px);
      --title-line: 1.06;
      --lead-size: 17px;
      --body-size: 18px;
      --body-leading: 1.75;
      --meta-size: 13px;
      --note-size: 14px;
      --table-size: 17px;
      --figure-size: 13px;
      --subheading-size: 18px;
      --recommendation-size: 20px;
      --claim-size: 22px;
      --claim-leading: 1.35;
      --metric-size: 40px;
      --metric-leading: 1;
      --unit-min: 13px;
      --metric-column: 240px;
      --metric-gap: 24px;
      --tap-size: 44px;
      --panel-max: 720px;
      --panel-offset: 8px;
      --panel-response: 0.38;
      --fade-duration: 180ms;
      --fade-delay: 60ms;
      --stuck-height: 52px;
      --stat-size: clamp(32px, 6.1cqi, 56px);
      --response-call-share: 50%;
      --response-server-share: 20%;
      --response-reserve-share: calc(100% / 7.5);
      --response-target-position: calc(100% * 5 / 6);
      --mobile-title-size: clamp(24px, 7.5vw, 32px);
      --mobile-claim-size: 20px;
      --mobile-metric-size: 32px;
      --mobile-stat-size: clamp(32px, 10vw, 40px);
      --mobile-subheading-size: 18px;
      --mobile-recommendation-size: 18px;
      --mobile-number-size: 13px;
      --mobile-row-inset: 20px;
    }

    :root[data-theme="dark"] {
      color-scheme: dark;
      --bg: #0C0D0C;
      --bg-2: #141614;
      --ink: #ECEDEA;
      --ink-2: #A0A39E;
      --ink-3: #666A64;
      --rule: #242724;
      --rule-strong: #ECEDEA;
      --accent: #4FD69C;
      --accent-soft: rgb(79 214 156 / 10%);
      --accent-press: rgb(79 214 156 / 18%);
      --focus: #4FD69C;
      --scrollbar-thumb: #666A64;
    }

    @media (prefers-color-scheme: dark) {
      :root:not([data-theme]) {
        color-scheme: dark;
        --bg: #0C0D0C;
        --bg-2: #141614;
        --ink: #ECEDEA;
        --ink-2: #A0A39E;
        --ink-3: #666A64;
        --rule: #242724;
        --rule-strong: #ECEDEA;
        --accent: #4FD69C;
        --accent-soft: rgb(79 214 156 / 10%);
        --accent-press: rgb(79 214 156 / 18%);
        --focus: #4FD69C;
        --scrollbar-thumb: #666A64;
      }
    }

    @media (prefers-reduced-transparency: reduce) {
      :root {
        --accent-soft: #E7F2EC;
        --accent-press: #D5E9DE;
      }

      :root[data-theme="dark"] {
        --accent-soft: #19271F;
        --accent-press: #22392C;
      }
    }

    @media (prefers-reduced-transparency: reduce) and (prefers-color-scheme: dark) {
      :root:not([data-theme]) {
        --accent-soft: #19271F;
        --accent-press: #22392C;
      }
    }

    @media (prefers-contrast: more) {
      :root {
        --ink-2: var(--ink);
        --rule: var(--rule-strong);
        --accent-soft: transparent;
        --accent-press: var(--bg-2);
        --scrollbar-thumb: var(--ink);
      }
    }

    @media (forced-colors: active) {
      :root {
        --bg: Canvas;
        --bg-2: Canvas;
        --ink: CanvasText;
        --ink-2: CanvasText;
        --ink-3: GrayText;
        --rule: CanvasText;
        --rule-strong: CanvasText;
        --accent: LinkText;
        --accent-soft: Highlight;
        --accent-press: Highlight;
        --focus: Highlight;
        --scrollbar-thumb: CanvasText;
        --scrollbar-thumb-hover: CanvasText;
        --scrollbar-thumb-active: Highlight;
      }

      .index-summary:focus-visible,
      .control:focus-visible,
      .skip-link:focus-visible,
      a:focus-visible,
      button:focus-visible,
      summary:focus-visible,
      input:focus-visible,
      select:focus-visible,
      textarea:focus-visible,
      [tabindex]:focus-visible {
        outline: var(--line-strong) solid Highlight;
        outline-offset: var(--focus-outline-offset);
      }
    }

    *,
    *::before,
    *::after {
      box-sizing: border-box;
    }

    html {
      scroll-behavior: smooth;
      background: var(--bg);
      color: var(--ink);
      font-family: var(--font-body);
    }

    .table-scroll::-webkit-scrollbar {
      display: none;
    }

    body {
      min-width: var(--zero);
      margin: var(--zero);
      background: var(--bg);
      color: var(--ink);
      font-size: var(--body-size);
      line-height: var(--body-leading);
      word-break: keep-all;
      overflow-wrap: break-word;
    }

    @media (hover: hover) and (pointer: fine) {
      html {
        scrollbar-gutter: stable;
      }

      @supports not selector(::-webkit-scrollbar) {
        html {
          scrollbar-width: thin;
          scrollbar-color: var(--scrollbar-thumb) var(--bg);
        }
      }

      html::-webkit-scrollbar {
        width: var(--scrollbar-size);
        height: var(--scrollbar-size);
        background: var(--bg);
      }

      html::-webkit-scrollbar-track {
        background: var(--bg);
        box-shadow: inset var(--line) 0 0 var(--rule);
      }

      html::-webkit-scrollbar-thumb {
        min-height: var(--scrollbar-thumb-min);
        border: solid transparent;
        border-width: var(--scrollbar-inset-block) var(--scrollbar-inset-end) var(--scrollbar-inset-block) var(--scrollbar-inset-start);
        background-color: var(--scrollbar-thumb);
        background-clip: padding-box;
      }

      html::-webkit-scrollbar-thumb:hover,
      html::-webkit-scrollbar-thumb:active {
        border-width: var(--scrollbar-inset-block) var(--scrollbar-inset-end-hover) var(--scrollbar-inset-block) var(--scrollbar-inset-start-hover);
        background-color: var(--scrollbar-thumb-hover);
      }

      html::-webkit-scrollbar-thumb:active {
        background-color: var(--scrollbar-thumb-active);
      }

      html::-webkit-scrollbar-corner {
        background: var(--bg);
      }
    }

    button,
    summary {
      font: inherit;
    }

    button {
      color: inherit;
    }

    a {
      color: inherit;
    }

    .skip-link {
      position: absolute;
      z-index: 5;
      inset-block-start: var(--space-2);
      inset-inline-start: var(--page-gutter);
      padding: var(--space-1) var(--space-2);
      transform: translateY(calc(-100% - var(--space-2)));
      background: var(--ink);
      color: var(--bg);
      font-size: var(--meta-size);
      text-decoration: none;
    }

    .skip-link:not(:focus-visible) {
      width: var(--line);
      height: var(--line);
      padding: var(--zero);
      overflow: hidden;
      clip-path: inset(100%);
      opacity: 0;
      pointer-events: none;
      white-space: nowrap;
    }

    .skip-link:focus-visible {
      width: auto;
      height: auto;
      padding: var(--space-1) var(--space-2);
      clip-path: none;
      opacity: 1;
      pointer-events: auto;
      transform: translateY(var(--zero));
    }

    .page-shell {
      width: min(100%, var(--container-max));
      margin-inline: auto;
      padding: var(--space-1) var(--page-gutter) var(--space-7);
    }

    .hero {
      position: relative;
      margin-block-end: var(--space-4);
    }

    .hero-topline {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: var(--space-2);
      height: var(--topline-height);
      margin-block-end: var(--space-2);
    }

    .eyebrow {
      margin: var(--zero);
      color: var(--accent);
      font-size: var(--meta-size);
      font-weight: 600;
      letter-spacing: var(--eyebrow-tracking);
      line-height: 1.4;
    }

    .control {
      display: inline-grid;
      place-items: center;
      min-width: var(--tap-size);
      min-height: var(--tap-size);
      padding: var(--zero);
      border: var(--zero);
      border-radius: var(--zero);
      background: transparent;
      cursor: pointer;
    }

    .theme-control {
      justify-self: end;
      color: var(--ink-2);
    }

    .theme-control:active {
      color: var(--ink);
    }

    .theme-control svg {
      display: block;
      justify-self: end;
      width: var(--icon-size);
      height: var(--icon-size);
      fill: none;
      stroke: currentColor;
      stroke-width: var(--icon-stroke);
      stroke-linecap: round;
    }

    .hero-grid h1 {
      max-width: 100%;
      margin: var(--zero);
      font-size: var(--title-size);
      font-weight: 700;
      letter-spacing: var(--title-tracking);
      line-height: var(--title-line);
      text-wrap: balance;
    }

    .hero-grid h1 span {
      display: block;
    }

    .lede {
      max-width: var(--lead-max);
      margin: var(--space-3) var(--zero) var(--zero);
      color: var(--ink-2);
      font-size: var(--lead-size);
      font-weight: 400;
      line-height: 1.6;
      text-wrap: pretty;
    }

    .detail-content p,
    .detail-content ul,
    .detail-content ol,
    .report-footer {
      text-wrap: pretty;
    }

    @media (min-width: 1024px) {
      .page-shell {
        padding-block-start: var(--zero);
      }

      .hero {
        margin-block-end: var(--hero-index-gap);
      }

      .hero-topline {
        margin-block-end: var(--space-2);
      }

      .hero-grid {
        display: grid;
        grid-template-columns: repeat(12, minmax(var(--zero), 1fr));
        column-gap: var(--space-3);
        align-items: last baseline;
      }

      .hero-grid h1 {
        grid-column: 1 / span 7;
      }

      .hero-grid .lede {
        grid-column: 8 / span 5;
        max-width: none;
        margin: var(--zero);
      }

      .summary-meta {
        height: var(--meta-size);
      }
    }

    .index-list {
      border-block-start: var(--line-strong) solid var(--rule-strong);
    }

    .index-item {
      position: relative;
      border-block-end: var(--line) solid var(--rule);
    }

    @media (min-width: 1024px) {
      .index-item::after {
        position: absolute;
        inset-block: var(--zero);
        inset-inline-start: calc(100% - var(--metric-column) - var(--metric-gap));
        border-inline-start: var(--line) solid var(--rule);
        content: "";
        pointer-events: none;
        z-index: 3;
      }

      .index-summary {
        background-image: linear-gradient(var(--rule), var(--rule));
        background-size: var(--line) 100%;
        background-repeat: no-repeat;
        /* Percentage positioning subtracts the image width; restore the 1px. */
        background-position: calc(100% - var(--metric-column) - var(--metric-gap) + var(--line)) var(--zero);
      }
    }

    .stuck-sentinel {
      position: absolute;
      inset-block-start: var(--zero);
      inset-inline-start: var(--zero);
      width: var(--line);
      height: var(--line);
      pointer-events: none;
    }

    .index-summary {
      position: sticky;
      z-index: 3;
      inset-block-start: var(--zero);
      display: grid;
      grid-template-columns: minmax(var(--zero), 1fr) var(--metric-column);
      grid-template-rows: auto auto;
      grid-template-areas: "meta ." "claim metric";
      column-gap: var(--metric-gap);
      row-gap: var(--label-gap);
      align-items: start;
      width: 100%;
      min-height: var(--tap-size);
      padding: var(--space-2) var(--zero);
      border: var(--zero) solid transparent;
      border-radius: var(--zero);
      background-color: var(--bg);
      color: var(--ink);
      cursor: pointer;
      list-style: none;
      text-align: start;
    }

    .index-summary::-webkit-details-marker,
    .index-summary::marker {
      display: none;
      content: "";
    }

    @media (min-width: 768px) {
      .index-summary::before {
        position: absolute;
        z-index: -1;
        inset-block: var(--zero);
        inset-inline-start: calc(-1 * var(--space-4));
        width: var(--space-4);
        background: var(--bg);
        content: "";
        pointer-events: none;
      }
    }

    .index-summary::after {
      position: absolute;
      inset-inline: var(--zero);
      inset-block-end: var(--zero);
      height: var(--line);
      background: var(--rule);
      content: "";
      opacity: 0;
      pointer-events: none;
    }

    .index-item.is-stuck .index-summary::after {
      opacity: 1;
    }

    .summary-meta {
      grid-area: meta;
      display: flex;
      align-items: baseline;
      gap: var(--meta-gap);
      min-width: var(--zero);
      color: var(--ink-2);
      font-size: var(--meta-size);
      line-height: 1;
    }

    .summary-number {
      color: var(--ink-2);
      font-family: var(--font-mono);
      font-size: var(--meta-size);
      font-weight: 500;
      line-height: 1;
      font-variant-numeric: tabular-nums;
    }

    .summary-title {
      color: var(--ink-2);
      font-size: var(--meta-size);
      font-weight: 600;
      line-height: 1;
    }

    .summary-claim {
      grid-area: claim;
      align-self: start;
      color: var(--ink);
      font-size: var(--claim-size);
      font-weight: 500;
      letter-spacing: var(--claim-tracking);
      line-height: var(--claim-leading);
      text-wrap: balance;
    }

    .summary-metric {
      grid-area: metric;
      position: absolute;
      inset-block-start: var(--summary-metric-offset);
      inset-inline: var(--zero);
      display: flex;
      flex-direction: row-reverse;
      align-items: baseline;
      justify-content: flex-start;
      gap: var(--space-1);
      height: var(--metric-size);
      min-width: var(--zero);
      text-align: start;
      white-space: nowrap;
      align-self: baseline;
    }

    .summary-metric-value {
      color: var(--ink);
      font-size: var(--metric-size);
      font-weight: 300;
      line-height: var(--metric-leading);
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
      text-align: end;
    }

    .summary-metric-value .unit {
      margin-inline-start: var(--unit-offset);
      font-size: max(var(--unit-min), var(--unit-scale));
      font-weight: 500;
      vertical-align: baseline;
    }

    .summary-metric-label {
      color: var(--ink-2);
      font-size: var(--meta-size);
      font-weight: 500;
      line-height: 1;
      text-align: end;
    }

    .detail-panel {
      width: calc(100% + var(--space-5));
      margin-inline-start: calc(-1 * var(--space-5));
      height: auto;
      overflow: visible;
    }

    html[data-enhanced] .detail-panel {
      overflow: clip;
    }

    html[data-enhanced] .index-item.is-opening .detail-panel {
      height: var(--panel-height, var(--zero));
      will-change: height;
    }

    .detail-content {
      display: flex;
      flex-direction: column;
      gap: var(--space-3);
      max-width: none;
      padding-block: var(--space-2) var(--space-5);
      padding-inline-start: var(--space-5);
      padding-inline-end: calc(var(--metric-column) + var(--metric-gap));
      color: var(--ink);
      font-size: var(--body-size);
      line-height: var(--body-leading);
      opacity: 1;
      transform: translateY(var(--zero));
      transition: none;
    }

    .index-item.is-opening .detail-content {
      opacity: 0;
      transform: translateY(var(--panel-offset));
      transition: none;
    }

    .index-item.is-opening.is-revealing .detail-content {
      opacity: 1;
      transform: translateY(var(--zero));
      transition: opacity var(--fade-duration) ease var(--fade-delay), transform var(--fade-duration) ease var(--fade-delay);
    }

    .index-item.is-immediate .detail-content {
      opacity: 1;
      transform: translateY(var(--zero));
      transition: none;
    }

    .detail-content > :first-child {
      margin-block-start: var(--zero);
    }

    .detail-content > :last-child {
      margin-block-end: var(--zero);
    }

    .detail-content > p,
    .detail-content > h3,
    .detail-content > .content-list,
    .detail-content > .recommendations {
      max-width: var(--panel-max);
    }

    .detail-content p,
    .detail-content h3,
    .detail-content ul,
    .detail-content ol,
    .detail-content figure,
    .detail-content .summary-stats,
    .detail-content .table-scroll {
      margin-block: var(--zero);
    }

    .detail-content h3 {
      color: var(--ink);
      font-size: var(--subheading-size);
      font-weight: 700;
      letter-spacing: var(--subheading-tracking);
      line-height: 1.3;
      text-wrap: balance;
    }

    .detail-content strong {
      font-weight: 700;
    }

    .summary-stats {
      container-type: inline-size;
      display: grid;
      grid-auto-flow: column;
      grid-auto-columns: minmax(var(--zero), 1fr);
      border-block: var(--line) solid var(--rule-strong);
    }

    .summary-stat {
      min-width: var(--zero);
      padding: var(--space-2) var(--space-1) var(--space-2) var(--zero);
    }

    .summary-stat + .summary-stat {
      padding-inline-start: var(--space-2);
      border-inline-start: var(--line) solid var(--rule);
    }

    .summary-stat-label,
    .summary-stat-note {
      display: block;
      color: var(--ink-2);
      font-size: var(--meta-size);
      line-height: 1.5;
    }

    .summary-stat-label {
      font-weight: 600;
      letter-spacing: var(--stat-tracking);
    }

    .summary-stat-value {
      display: block;
      margin-block: var(--space-1);
      color: var(--ink);
      font-size: var(--stat-size);
      font-weight: 300;
      line-height: 1;
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }

    .summary-stat-note {
      font-size: var(--note-size);
    }

    .detail-content > :is(.summary-stats, .table-scroll) + :is(.summary-stats, .table-scroll) {
      margin-block-start: var(--ruled-block-gap-extra);
    }

    .detail-content:has(> :is(.summary-stats, .table-scroll):last-child) {
      padding-block-end: var(--space-6);
    }

    .content-list,
    .recommendations {
      padding: var(--zero);
      list-style: none;
    }

    .content-list {
      display: grid;
      gap: var(--space-1);
      margin-inline-start: calc(-1 * var(--space-2));
    }

    .content-list li {
      display: grid;
      grid-template-columns: var(--space-2) minmax(var(--zero), 1fr);
      align-items: baseline;
    }

    .content-list li::before {
      grid-column: 1;
      grid-row: 1;
      justify-self: start;
      align-self: start;
      margin-block-start: calc((var(--body-size) * var(--body-leading) - var(--line)) / 2);
      width: var(--space-1);
      height: var(--line);
      background: var(--ink-2);
      content: "";
    }

    .recommendations {
      display: grid;
      gap: var(--space-3);
      margin-inline-start: calc(-1 * var(--space-4));
      counter-reset: recommendation;
    }

    .recommendations li {
      display: grid;
      grid-template-columns: var(--space-4) minmax(var(--zero), 1fr);
      align-items: baseline;
      font-size: var(--recommendation-size);
      font-weight: 500;
      line-height: 1.55;
      counter-increment: recommendation;
    }

    .recommendations li::before {
      grid-column: 1;
      grid-row: 1;
      justify-self: end;
      padding-inline-end: var(--space-1);
      color: var(--accent);
      content: counter(recommendation) ".";
      font-family: var(--font-mono);
      font-size: var(--body-size);
      font-weight: 500;
      line-height: 1.55;
      font-variant-numeric: tabular-nums;
    }

    .table-scroll {
      position: relative;
      max-width: 100%;
      overflow-x: auto;
      overscroll-behavior-inline: contain;
      scrollbar-width: none;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      color: var(--ink);
      font-size: var(--table-size);
      line-height: 1.55;
      font-variant-numeric: tabular-nums;
    }

    th,
    td {
      padding: var(--space-1) var(--space-2) var(--space-1) var(--zero);
      border: var(--zero) solid transparent;
      border-block-end: var(--line) solid var(--rule);
      text-align: start;
      vertical-align: top;
    }

    th:first-child,
    td:first-child {
      white-space: nowrap;
    }

    th.numeric,
    td.numeric {
      text-align: end;
      white-space: nowrap;
    }

    thead th {
      border-block: var(--line) solid var(--rule-strong);
      color: var(--ink-2);
      font-size: var(--meta-size);
      font-weight: 600;
      letter-spacing: var(--table-tracking);
    }

    tbody tr:last-child td {
      border-block-end-color: var(--rule-strong);
    }

    .comparison-table th:first-child,
    .comparison-table td:first-child {
      position: sticky;
      inset-inline-start: var(--zero);
      z-index: 1;
      background: var(--bg);
    }

    .comparison-table th:first-child::after,
    .comparison-table td:first-child::after {
      position: absolute;
      inset-block: var(--zero);
      inset-inline-end: calc(-1 * var(--table-sticky-fade));
      width: var(--table-sticky-fade);
      background: linear-gradient(to right, var(--bg), var(--mask-clear));
      content: "";
      opacity: 0;
      pointer-events: none;
    }

    .table-scroll.is-scrolled .comparison-table th:first-child::after,
    .table-scroll.is-scrolled .comparison-table td:first-child::after {
      opacity: 1;
    }

    .comparison-table thead th:first-child {
      z-index: 2;
    }

    .table-scroll.has-overflow:not(.is-at-end) {
      -webkit-mask-image: linear-gradient(to right, var(--mask-opaque) 0, var(--mask-opaque) calc(100% - var(--table-fade-size)), var(--mask-clear) 100%);
      mask-image: linear-gradient(to right, var(--mask-opaque) 0, var(--mask-opaque) calc(100% - var(--table-fade-size)), var(--mask-clear) 100%);
    }

    .response-figure {
      display: grid;
      gap: var(--space-1);
      margin: var(--zero);
      container-name: response-figure;
      container-type: inline-size;
    }

    .chart-scroll {
      max-width: 100%;
      overflow-x: hidden;
      overscroll-behavior-inline: contain;
    }

    .response-chart {
      display: block;
      height: auto;
      color: var(--ink);
    }

    .response-chart--desktop {
      display: none;
      width: var(--chart-fixed-width);
    }

    .response-chart--mobile {
      position: relative;
      width: 100%;
      height: var(--space-5);
      min-width: var(--zero);
    }

    .response-bar {
      position: absolute;
      inset-block-start: var(--space-2);
      height: var(--space-2);
    }

    .response-bar--call {
      width: var(--response-call-share);
      background: var(--ink);
    }

    .response-bar--server {
      inset-inline-start: var(--response-call-share);
      width: var(--response-server-share);
      background: var(--accent);
    }

    .response-bar--reserve {
      inset-inline-start: calc(var(--response-call-share) + var(--response-server-share));
      width: var(--response-reserve-share);
      border: var(--line) solid var(--rule-strong);
      background: repeating-linear-gradient(135deg, var(--bg-2) 0 var(--hatch-size), var(--ink-2) var(--hatch-size) calc(var(--hatch-size) + var(--line)));
    }

    .response-marker {
      position: absolute;
      inset-block: var(--space-1);
      border-inline-start: var(--line) solid var(--ink-2);
    }

    .response-marker--target {
      inset-inline-start: var(--response-target-position);
    }

    .response-marker--limit {
      inset-inline-end: var(--zero);
    }

    .response-chart text {
      fill: currentColor;
      font-family: var(--font-body);
      font-size: var(--figure-size);
    }

    .response-chart .chart-segment-label {
      font-size: var(--chart-label-size);
    }

    .response-chart .chart-mono {
      font-family: var(--font-mono);
      font-variant-numeric: tabular-nums;
    }

    .response-chart .chart-muted {
      fill: var(--ink-2);
    }

    .response-chart .chart-marker {
      stroke: var(--ink-2);
      stroke-width: var(--line);
    }

    .response-chart .chart-baseline {
      stroke: var(--rule);
      stroke-width: var(--line);
    }

    .response-chart .chart-hatch-line {
      stroke: var(--ink-2);
      stroke-width: var(--line);
    }

    .chart-legend {
      display: grid;
      gap: var(--zero);
      padding: var(--zero);
      list-style: none;
    }

    .chart-legend li {
      display: grid;
      grid-template-columns: var(--space-2) minmax(var(--zero), 1fr) auto;
      column-gap: var(--space-2);
      align-items: baseline;
      padding-block: var(--space-1);
      border-block-end: var(--line) solid var(--rule);
      font-size: var(--body-size);
      line-height: 1.5;
    }

    .chart-legend-name {
      grid-column: 2;
    }

    .chart-legend-value {
      grid-column: 3;
      font-variant-numeric: tabular-nums;
      text-align: end;
    }

    .chart-swatch {
      grid-column: 1;
      grid-row: 1;
      width: var(--space-2);
      height: var(--space-2);
      align-self: center;
      background: var(--ink);
    }

    .chart-swatch--server {
      background: var(--accent);
    }

    .chart-swatch--reserve {
      border: var(--line) solid var(--rule-strong);
      background: repeating-linear-gradient(135deg, var(--bg-2) 0 var(--hatch-size), var(--ink-2) var(--hatch-size) calc(var(--hatch-size) + var(--line)));
    }

    .chart-marker-swatch {
      grid-column: 1;
      grid-row: 1;
      width: var(--space-2);
      height: var(--space-2);
      align-self: center;
      justify-self: center;
      border-inline-start: var(--line) solid var(--ink-2);
    }

    .figure-caption {
      margin-block-start: var(--space-1);
      color: var(--ink-2);
      font-size: var(--meta-size);
      line-height: 1.5;
    }

    @container response-figure (min-width: 920px) {
      .response-chart--desktop {
        display: block;
      }

      .response-chart--mobile,
      .chart-legend {
        display: none;
      }
    }

    .report-footer {
      margin-block-start: var(--space-6);
      padding-block-start: var(--space-2);
      border-block-start: var(--line) solid var(--rule-strong);
      color: var(--ink-2);
      font-size: var(--note-size);
      line-height: 1.6;
    }

    .report-footer p {
      margin-block: var(--space-1);
    }

    :focus {
      outline: none;
    }

    .index-summary:focus-visible,
    .control:focus-visible,
    .skip-link:focus-visible,
    a:focus-visible,
    button:focus-visible,
    summary:focus-visible,
    input:focus-visible,
    select:focus-visible,
    textarea:focus-visible,
    [tabindex]:focus-visible {
      outline: var(--line-strong) solid var(--focus);
      outline-offset: var(--focus-outline-offset);
    }

    .index-summary:focus-visible {
      z-index: 4;
    }

    @media (hover: hover) {
      .index-item:not([open]) .index-summary:hover {
        background-color: var(--accent-soft);
      }

      .index-item:not([open]) .index-summary:hover .summary-metric-value {
        color: var(--accent);
      }
    }

    .index-summary:active {
      background-color: var(--accent-press);
    }

    @media (min-width: 768px) and (max-width: 1023px) {
      :root {
        --page-gutter: 32px;
        --metric-column: var(--tablet-metric-column);
        --metric-gap: var(--tablet-metric-gap);
      }

      .index-summary {
        grid-template-columns: var(--tablet-number-column) minmax(var(--zero), 1fr) var(--metric-column);
        grid-template-rows: auto;
        grid-template-areas: "meta claim metric";
      }

      .summary-meta {
        display: grid;
        align-content: start;
        gap: var(--space-1);
      }

      .summary-claim,
      .summary-metric {
        align-self: start;
      }

      .summary-metric {
        display: grid;
        justify-content: end;
        justify-items: end;
        align-content: start;
        gap: var(--zero);
        text-align: end;
      }

      .summary-metric-label {
        grid-row: 2;
        text-align: end;
      }

      .summary-metric-value {
        grid-row: 1;
      }

      .detail-content {
        padding-inline-start: calc(var(--space-5) + var(--tablet-number-column) + var(--metric-gap));
        padding-inline-end: var(--zero);
      }
    }

    @media (max-width: 767px) {
      :root {
        --page-gutter: var(--mobile-gutter);
        --title-size: var(--mobile-title-size);
        --title-line: 1.08;
        --lead-size: 18px;
        --stat-size: var(--mobile-stat-size);
        --subheading-size: var(--mobile-subheading-size);
        --recommendation-size: var(--mobile-recommendation-size);
        --metric-column: auto;
        --metric-gap: var(--space-1);
      }

      html {
        scroll-padding-block-start: var(--zero);
      }

      .page-shell {
        padding-block-start: var(--space-3);
        padding-block-end: var(--space-6);
      }

      .hero {
        margin-block-end: var(--space-5);
      }

      .hero-topline {
        height: auto;
        margin-block-end: var(--space-3);
      }

      .hero-grid {
        display: block;
      }

      .lede {
        margin-block-start: var(--space-2);
      }

      .index-summary {
        grid-template-columns: minmax(var(--zero), 1fr);
        grid-template-areas:
          "meta"
          "claim"
          "metric";
        column-gap: var(--space-1);
        row-gap: var(--space-1);
        padding-block: var(--mobile-row-inset);
      }

      .summary-meta,
      .summary-claim,
      .summary-metric {
        align-self: center;
      }

      .summary-meta {
        grid-area: meta;
        gap: var(--meta-gap);
        font-size: var(--mobile-number-size);
      }

      .summary-number {
        font-size: var(--mobile-number-size);
      }

      .summary-title {
        font-size: var(--meta-size);
        line-height: 1.55;
      }

      .summary-claim {
        grid-area: claim;
        font-size: var(--mobile-claim-size);
        line-height: 1.4;
      }

      .summary-metric {
        grid-area: metric;
        position: static;
        display: flex;
        flex-direction: row;
        align-items: baseline;
        justify-content: flex-start;
        gap: var(--space-1);
        height: auto;
        text-align: start;
      }

      .summary-metric-value {
        font-size: var(--mobile-metric-size);
      }

      .summary-metric-label {
        text-align: start;
      }

      .index-item.is-stuck .index-summary {
        grid-template-columns: minmax(var(--zero), 1fr);
        grid-template-areas: "meta";
        min-height: var(--stuck-height);
        height: var(--stuck-height);
        margin-block-end: calc(var(--summary-h, var(--stuck-height)) - var(--stuck-height));
        padding-block: var(--space-1);
      }

      .index-item.is-stuck .summary-claim,
      .index-item.is-stuck .summary-metric {
        display: none;
      }

      /* 라벨이 없는 줄은 붙은 머리에 주장을 라벨 크기 한 줄로 보여 번호만 남지 않게 한다. */
      .index-item.is-stuck .index-summary:not(:has(.summary-title)) {
        grid-template-columns: auto minmax(var(--zero), 1fr);
        grid-template-areas: "meta claim";
        column-gap: var(--meta-gap);
      }

      .index-item.is-stuck .index-summary:not(:has(.summary-title)) .summary-claim {
        display: block;
        align-self: center;
        min-width: var(--zero);
        overflow: hidden;
        color: var(--ink-2);
        font-size: var(--meta-size);
        font-weight: 600;
        line-height: 1.55;
        white-space: nowrap;
        text-overflow: ellipsis;
      }

      .detail-content {
        padding-block: var(--space-2) var(--space-4);
        padding-inline-start: var(--space-5);
        padding-inline-end: var(--zero);
      }

      .summary-stats {
        grid-template-columns: repeat(2, minmax(var(--zero), 1fr));
        grid-auto-flow: row;
      }

      .summary-stat:nth-child(odd) {
        border-inline-start: var(--zero);
        padding-inline-start: var(--zero);
      }

      .summary-stat:nth-child(n + 3) {
        border-block-start: var(--line) solid var(--rule);
      }

      .summary-stat:nth-child(even) {
        padding-inline-start: var(--space-2);
        border-inline-start: var(--line) solid var(--rule);
      }

      .content-list {
        margin-inline-start: var(--zero);
      }

      .content-list li {
        grid-template-columns: var(--space-2) minmax(var(--zero), 1fr);
      }

      .content-list li::before {
        margin-inline-start: var(--zero);
      }

      .recommendations {
        margin-inline-start: var(--zero);
      }

      .recommendations li {
        grid-template-columns: var(--space-3) minmax(var(--zero), 1fr);
      }

      .recommendations li::before {
        padding-inline-end: var(--zero);
        justify-self: start;
        margin-inline-start: var(--zero);
        margin-inline-end: var(--zero);
        font-size: var(--mobile-number-size);
      }

      .table-scroll table {
        width: max-content;
        min-width: 100%;
      }

      .table-scroll th,
      .table-scroll td {
        white-space: nowrap;
      }

      .chart-swatch {
        width: var(--swatch-size);
        height: var(--swatch-size);
      }
    }

    @media (prefers-reduced-motion: reduce) {
      html {
        scroll-behavior: auto;
      }

      .detail-content {
        transition-duration: var(--zero);
        transition-delay: var(--zero);
      }
    }

    @media print {
      :root {
        color-scheme: light;
        --bg: #FFFFFF;
        --bg-2: #FFFFFF;
        --ink: #0F0F0F;
        --ink-2: #333333;
        --ink-3: #666666;
        --rule: #A0A0A0;
        --rule-strong: #0F0F0F;
        --accent: #0B7A4B;
      }

      .page-shell {
        width: 100%;
        padding: var(--zero);
      }

      .theme-control {
        display: none;
      }

      .index-summary {
        position: static;
      }

      .detail-panel,
      html[data-enhanced] .detail-panel,
      details:not([open]) > .detail-panel {
        display: block;
        height: auto;
        overflow: visible;
      }

      .detail-content,
      .index-item.is-opening .detail-content,
      .index-item.is-immediate .detail-content {
        max-width: none;
        opacity: 1;
        transform: none;
        transition: none;
      }

      .table-scroll,
      .chart-scroll {
        overflow: visible;
      }
    }
  </style>
</head>
<body>
  <a class="skip-link" href="#main">본문으로 건너뛰기</a>
  <div class="page-shell">
    <!-- 머리 내용 교체 -->
    <header class="hero" id="top">
      <div class="hero-topline">
        <p class="eyebrow">주간 점검, 2026년 10월 22일</p>
        <button class="control theme-control" id="theme-toggle" type="button" aria-label="다크 모드 전환" aria-pressed="false">
          <svg viewBox="0 0 20 20" aria-hidden="true" focusable="false">
            <circle cx="10" cy="10" r="7.25"></circle>
            <path d="M10 2.75v14.5"></path>
          </svg>
        </button>
      </div>
      <div class="hero-grid">
        <h1>
          <span>결제 지연은 풀렸고,</span>
          <span>남은 것은 알림 누락이다</span>
        </h1>
        <p class="lede">지난주 결제 지연의 원인을 고친 뒤, 10월 15일부터 21일까지 이레 동안 결제와 알림을 지켜봤다.</p>
      </div>
    </header>

    <main id="main">
      <!-- 장부 섹션을 추가하거나 제거 -->
      <section class="index-list" aria-label="보고서 색인">
        <details class="index-item" id="s1" open>
          <span class="stuck-sentinel" aria-hidden="true"></span>
          <summary class="index-summary" id="summary-s1">
            <span class="summary-meta">
              <span class="summary-number">01</span>
              <span class="summary-title">요약</span>
            </span>
            <span class="summary-claim">결제는 정상으로 돌아왔고, 알림 도달률만 목표에 못 미쳤다.</span>
            <span class="summary-metric">
              <span class="summary-metric-value">0<span class="unit">건</span></span>
              <span class="summary-metric-label">지연된 결제</span>
            </span>
          </summary>
          <div class="detail-panel">
            <div class="detail-content">
              <div class="table-scroll">
                <table aria-label="영역별 요청 수와 결과">
                  <thead>
                    <tr><th scope="col">영역</th><th class="numeric" scope="col">요청 수</th><th scope="col">결과</th></tr>
                  </thead>
                  <tbody>
                    <tr><td>결제</td><td class="numeric">42,180</td><td>정상</td></tr>
                    <tr><td>로그인</td><td class="numeric">118,400</td><td>정상</td></tr>
                    <tr><td>푸시 알림</td><td class="numeric">49,640</td><td>안드로이드 13 이하에서 일부 누락</td></tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </details>

        <details class="index-item" id="s2" open>
          <span class="stuck-sentinel" aria-hidden="true"></span>
          <summary class="index-summary" id="summary-s2">
            <span class="summary-meta">
              <span class="summary-number">02</span>
              <span class="summary-title">원인과 조치</span>
            </span>
            <span class="summary-claim">지연은 결제 서버의 데이터베이스 연결이 바닥나서 생겼다.</span>
            <span class="summary-metric">
              <span class="summary-metric-value">4<span class="unit">배</span></span>
              <span class="summary-metric-label">늘린 연결 수</span>
            </span>
          </summary>
          <div class="detail-panel">
            <div class="detail-content">
              <p>저녁 8시부터 10시 사이 결제 요청이 평소의 세 배로 몰리면서, 데이터베이스 연결 32개가 모두 쓰였다. 새 요청은 빈 연결이 날 때까지 기다렸고, 그 대기가 결제 지연으로 보였다.</p>
              <ul class="content-list">
                <li>연결 수를 32개에서 128개로 늘렸다</li>
                <li>30초 넘게 쓰인 연결은 돌려받도록 했다</li>
                <li>연결 대기가 1초를 넘으면 경보가 울리게 했다</li>
              </ul>
              <p>고친 뒤 이레 동안 연결 대기 경보는 한 번도 울리지 않았다.</p>
              <div class="summary-stats" aria-label="조치 뒤 수치">
                <div class="summary-stat">
                  <span class="summary-stat-label">결제 성공률</span>
                  <span class="summary-stat-value">99.98%</span>
                  <span class="summary-stat-note">지난주 97.2%</span>
                </div>
                <div class="summary-stat">
                  <span class="summary-stat-label">비용 증가</span>
                  <span class="summary-stat-value">0원</span>
                  <span class="summary-stat-note">서버 추가 없음</span>
                </div>
              </div>
            </div>
          </div>
        </details>

        <details class="index-item" id="s3" open>
          <span class="stuck-sentinel" aria-hidden="true"></span>
          <summary class="index-summary" id="summary-s3">
            <span class="summary-meta">
              <span class="summary-number">03</span>
              <span class="summary-title">응답 시간</span>
            </span>
            <span class="summary-claim">결제 한 건의 응답 시간은 대부분 결제사 호출에 쓰인다.</span>
            <span class="summary-metric">
              <span class="summary-metric-value">71<span class="unit">%</span></span>
              <span class="summary-metric-label">결제사 호출 비중</span>
            </span>
          </summary>
          <div class="detail-panel">
            <div class="detail-content">
              <figure class="response-figure">
                <div class="chart-scroll">
                  <svg class="response-chart response-chart--desktop" viewBox="0 0 920 150" role="img" aria-labelledby="response-title response-desc">
                    <title id="response-title">결제 한 건의 응답 시간 구성</title>
                    <desc id="response-desc">응답 시간은 결제사 호출 150ms, 우리 서버 60ms, 목표까지 여유 40ms이며, 목표는 250ms이고 제한 시간은 300ms다.</desc>
                    <defs>
                      <pattern id="response-hatch-desktop" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                        <rect width="8" height="8" fill="var(--bg-2)"></rect>
                        <line class="chart-hatch-line" x1="0" y1="0" x2="0" y2="8"></line>
                      </pattern>
                    </defs>
                    <text class="chart-segment-label" x="0" y="18" text-anchor="start">결제사 호출 150ms</text>
                    <text class="chart-segment-label" x="460" y="18" text-anchor="start">우리 서버 60ms</text>
                    <text class="chart-segment-label" x="644" y="18" text-anchor="start">목표까지 여유 40ms</text>
                    <rect x="0" y="40" width="460" height="24" fill="var(--ink)"></rect>
                    <rect x="460" y="40" width="184" height="24" fill="var(--accent)"></rect>
                    <rect x="644" y="40" width="122.67" height="24" fill="url(#response-hatch-desktop)" stroke="var(--rule-strong)" stroke-width="1"></rect>
                    <line class="chart-marker" x1="766.67" y1="32" x2="766.67" y2="72"></line>
                    <line class="chart-marker" x1="919.5" y1="32" x2="919.5" y2="72"></line>
                    <text class="chart-muted" x="766.67" y="94" text-anchor="end">목표 250ms</text>
                    <text class="chart-muted" x="919.5" y="94" text-anchor="end">제한 시간 300ms</text>
                    <line class="chart-baseline" x1="0" y1="116" x2="920" y2="116"></line>
                    <text class="chart-muted" x="0" y="140" text-anchor="start"><tspan class="chart-mono">0</tspan></text>
                    <text class="chart-muted" x="306.67" y="140" text-anchor="middle"><tspan class="chart-mono">100</tspan></text>
                    <text class="chart-muted" x="613.33" y="140" text-anchor="middle"><tspan class="chart-mono">200</tspan></text>
                    <text class="chart-muted" x="919.5" y="140" text-anchor="end"><tspan class="chart-mono">300</tspan>ms</text>
                  </svg>
                  <div class="response-chart response-chart--mobile" role="img" aria-label="결제 한 건의 응답 시간 구성: 결제사 호출 150ms, 우리 서버 60ms, 목표까지 여유 40ms. 목표 250ms, 제한 시간 300ms.">
                    <span class="response-bar response-bar--call" aria-hidden="true"></span>
                    <span class="response-bar response-bar--server" aria-hidden="true"></span>
                    <span class="response-bar response-bar--reserve" aria-hidden="true"></span>
                    <span class="response-marker response-marker--target" aria-hidden="true"></span>
                    <span class="response-marker response-marker--limit" aria-hidden="true"></span>
                  </div>
                </div>
                <ul class="chart-legend" aria-label="응답 시간 범례">
                  <li><span class="chart-swatch"></span><span class="chart-legend-name">결제사 호출</span><span class="chart-legend-value">150ms</span></li>
                  <li><span class="chart-swatch chart-swatch--server"></span><span class="chart-legend-name">우리 서버</span><span class="chart-legend-value">60ms</span></li>
                  <li><span class="chart-swatch chart-swatch--reserve"></span><span class="chart-legend-name">목표까지 여유</span><span class="chart-legend-value">40ms</span></li>
                  <li><span class="chart-marker-swatch"></span><span class="chart-legend-name">목표</span><span class="chart-legend-value">250ms</span></li>
                  <li><span class="chart-marker-swatch"></span><span class="chart-legend-name">제한 시간</span><span class="chart-legend-value">300ms</span></li>
                </ul>
                <figcaption class="figure-caption">결제 요청 42,180건의 중앙값</figcaption>
              </figure>
              <p>지난주 1.9초였던 응답 시간이 0.21초로 돌아왔다. 남은 시간의 대부분은 결제사의 승인을 기다리는 시간이라, 우리 쪽에서 더 줄일 여지는 작다.</p>
            </div>
          </div>
        </details>

        <details class="index-item" id="s4" open>
          <span class="stuck-sentinel" aria-hidden="true"></span>
          <summary class="index-summary" id="summary-s4">
            <span class="summary-meta">
              <span class="summary-number">04</span>
              <span class="summary-title">알림 누락</span>
            </span>
            <span class="summary-claim">안드로이드 13 이하 기기에서만 알림이 18% 닿지 않는다.</span>
            <span class="summary-metric">
              <span class="summary-metric-value">3.9<span class="unit">%</span></span>
              <span class="summary-metric-label">전체에서 닿지 않은 알림</span>
            </span>
          </summary>
          <div class="detail-panel">
            <div class="detail-content">
              <h3>기기별 도달률</h3>
              <div class="table-scroll">
                <table class="comparison-table" aria-label="기기별 알림 도달률">
                  <thead>
                    <tr><th scope="col">기기</th><th class="numeric" scope="col">보낸 알림</th><th class="numeric" scope="col">닿은 알림</th><th class="numeric" scope="col">도달률</th><th scope="col">비고</th></tr>
                  </thead>
                  <tbody>
                    <tr><td>iOS</td><td class="numeric">18,240</td><td class="numeric">18,212</td><td class="numeric">99.8%</td><td>정상</td></tr>
                    <tr><td>안드로이드 14 이상</td><td class="numeric">21,530</td><td class="numeric">21,401</td><td class="numeric">99.4%</td><td>정상</td></tr>
                    <tr><td>안드로이드 13 이하</td><td class="numeric">9,870</td><td class="numeric">8,091</td><td class="numeric">82.0%</td><td>만료</td></tr>
                  </tbody>
                </table>
              </div>
              <p>전체 도달률은 96.1%로 목표 99%에 못 미쳤다. 닿지 않은 알림은 모두 보낸 지 4시간이 지나 만료된 것이다. 절전 모드의 기기가 늦게 깨어나면서 만료 시간을 넘겼다.</p>
            </div>
          </div>
        </details>

        <details class="index-item" id="s5" open>
          <span class="stuck-sentinel" aria-hidden="true"></span>
          <summary class="index-summary" id="summary-s5">
            <span class="summary-meta">
              <span class="summary-number">05</span>
              <span class="summary-title">다음 할 일</span>
            </span>
            <span class="summary-claim">만료 시간과 우선순위를 바꿔 늦게 깨어나는 기기에도 알림이 닿게 한다.</span>
            <span class="summary-metric">
              <span class="summary-metric-value">다음 주</span>
              <span class="summary-metric-label">다시 잴 때</span>
            </span>
          </summary>
          <div class="detail-panel">
            <div class="detail-content">
              <ol class="recommendations">
                <li>알림 만료 시간을 4시간에서 24시간으로 늘린다.</li>
                <li>안드로이드 13 이하 기기에는 높은 우선순위로 보낸다.</li>
              </ol>
            </div>
          </div>
        </details>
      </section>
    </main>

    <!-- 꼬리 내용 교체 -->
    <footer class="report-footer">
      <p>2026년 10월 22일 기준. 결제 서버와 알림 서버의 기록을 대조했다.</p>
      <p>서소영 작성</p>
    </footer>
  </div>

  <script>
(() => {
  const root = document.documentElement;
  const items = [...document.querySelectorAll(".index-item")];
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const states = new Map();
  const initialHashItem = items.find(item => item.id === window.location.hash.slice(1));
  const initialIndex = initialHashItem ? items.indexOf(initialHashItem) : 0;
  const tableScrolls = [...document.querySelectorAll(".table-scroll")];
  const springResponse = Number.parseFloat(getComputedStyle(root).getPropertyValue("--panel-response"));
  const springK = Math.pow(2 * Math.PI / springResponse, 2);
  const springC = 4 * Math.PI / springResponse;
  let endCheckQueued = false;
  let forceEndCheckQueued = false;
  let userScrollIntent = false;
  let initialHashSettled = false;

  function setHash(item) {
    const next = window.location.pathname + window.location.search + "#" + item.id;
    window.history.replaceState(null, "", next);
  }

  function scrollToSection(item, behavior) {
    const index = items.indexOf(item);
    openThrough(index);
    // Use the section start: its summary may already be sticky in the viewport.
    const following = items.slice(index + 1).filter(next =>
      next.querySelector("summary").getBoundingClientRect().top - item.getBoundingClientRect().top <= window.innerHeight * 0.7
    );
    following.forEach(next => openImmediately(next, states.get(next)));
    const sectionTop = window.scrollY + item.getBoundingClientRect().top;
    if (document.scrollingElement.scrollHeight - window.innerHeight < sectionTop) {
      items.slice(index + 1).forEach(next => openImmediately(next, states.get(next)));
    }
    measureSummaryHeights();
    const startY = window.scrollY;
    const requestedTop = startY + item.getBoundingClientRect().top;
    const maximumTop = Math.max(0, document.scrollingElement.scrollHeight - window.innerHeight);
    const targetTop = Math.min(requestedTop, maximumTop);
    window.scrollTo({ top: requestedTop, behavior });
    return { moved: Math.abs(targetTop - startY) > 1, behavior, targetTop };
  }

  function updateTableFade(tableScroll) {
    if (!tableScroll.clientWidth) return;
    const hasOverflow = tableScroll.scrollWidth > tableScroll.clientWidth + 1;
    const atEnd = tableScroll.scrollLeft + tableScroll.clientWidth >= tableScroll.scrollWidth - 1;
    tableScroll.classList.toggle("has-overflow", hasOverflow);
    tableScroll.classList.toggle("is-at-end", atEnd);
    tableScroll.classList.toggle("is-scrolled", tableScroll.scrollLeft > 0);
  }

  function updateTableFades() {
    tableScrolls.forEach(updateTableFade);
  }

  function syncStuckStates() {
    const nextStates = items.map(item => {
      const sentinel = item.querySelector(".stuck-sentinel");
      if (!sentinel) return [item, false];
      const rect = sentinel.getBoundingClientRect();
      const itemRect = item.getBoundingClientRect();
      return [item, item.open && rect.bottom <= 0 && itemRect.bottom > 0];
    });
    nextStates.forEach(([item, isStuck]) => {
      item.classList.toggle("is-stuck", isStuck);
    });
  }

  function measureSummaryHeights() {
    const stuckItems = items.filter(item => item.classList.contains("is-stuck"));
    stuckItems.forEach(item => item.classList.remove("is-stuck"));
    items.forEach(item => {
      const summary = item.querySelector("summary");
      summary.style.setProperty("--summary-h", summary.getBoundingClientRect().height + "px");
    });
    stuckItems.forEach(item => item.classList.add("is-stuck"));
  }

  function measurePanelHeight(item) {
    const panel = item.querySelector(".detail-panel");
    const wasOpen = item.open;
    panel.style.height = "auto";
    item.open = true;
    const height = panel.scrollHeight;
    item.open = wasOpen;
    panel.style.removeProperty("height");
    return height;
  }

  function openImmediately(item, state) {
    if (state.raf !== null) {
      cancelAnimationFrame(state.raf);
      state.raf = null;
    }
    const panel = item.querySelector(".detail-panel");
    const summary = item.querySelector("summary");
    state.targetOpen = true;
    state.target = state.maxHeight;
    state.x = state.maxHeight;
    state.v = 0;
    item.classList.add("is-immediate");
    item.classList.remove("is-opening", "is-revealing");
    item.open = true;
    panel.style.removeProperty("--panel-height");
    summary.setAttribute("aria-expanded", "true");
    requestAnimationFrame(() => item.classList.remove("is-immediate"));
  }

  function openWithSpring(item, state) {
    if (state.targetOpen) return;
    if (reducedMotion.matches) {
      openImmediately(item, state);
      return;
    }
    const panel = item.querySelector(".detail-panel");
    const summary = item.querySelector("summary");
    state.targetOpen = true;
    state.target = state.maxHeight;
    state.x = Math.max(0, state.x);
    item.open = true;
    panel.style.setProperty("--panel-height", state.x + "px");
    item.classList.remove("is-immediate", "is-revealing");
    item.classList.add("is-opening");
    summary.setAttribute("aria-expanded", "true");
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        if (item.classList.contains("is-opening")) item.classList.add("is-revealing");
      });
    });
    let previousTime = 0;
    state.raf = requestAnimationFrame(function frame(time) {
      const dt = Math.min((time - (previousTime || time)) / 1000, 1 / 30);
      previousTime = time;
      state.v += (-springK * (state.x - state.target) - springC * state.v) * dt;
      state.x += state.v * dt;
      state.x = Math.max(0, state.x);
      panel.style.setProperty("--panel-height", state.x + "px");
      if (Math.abs(state.x - state.target) < 0.5 && Math.abs(state.v) < 1) {
        state.x = state.target;
        state.v = 0;
        state.raf = null;
        panel.style.removeProperty("--panel-height");
        item.classList.remove("is-opening", "is-revealing");
        updateTableFades();
        syncStuckStates();
        return;
      }
      state.raf = requestAnimationFrame(frame);
    });
  }

  function openThrough(index, options = {}) {
    for (let current = 0; current <= index; current += 1) {
      openImmediately(items[current], states.get(items[current]));
    }
    if (options.updateAddress) setHash(items[index]);
    const movement = options.scrollBehavior ? scrollToSection(items[index], options.scrollBehavior) : null;
    requestAnimationFrame(updateTableFades);
    return movement;
  }

  function openAboveRevealLine() {
    const line = window.innerHeight * 0.7;
    const atEnd = window.scrollY + window.innerHeight >= document.scrollingElement.scrollHeight - 1;
    // Capture all eligible rows before opening any of them changes later positions.
    const visible = items.filter(item => atEnd || item.querySelector("summary").getBoundingClientRect().top <= line);
    visible.forEach(item => {
      if (!states.get(item).targetOpen) openImmediately(item, states.get(item));
    });
  }

  function openRowsCrossingRevealLine(force = false) {
    if (!userScrollIntent && !force) return;
    const line = window.innerHeight * 0.7;
    items.forEach(item => {
      const state = states.get(item);
      if (!state.targetOpen && item.querySelector("summary").getBoundingClientRect().top <= line) {
        openWithSpring(item, state);
      }
    });
  }

  function openRemainingAtEnd(force = false) {
    if (!userScrollIntent && !force) return;
    const documentHeight = document.scrollingElement.scrollHeight;
    if (window.scrollY + window.innerHeight < documentHeight - 1) return;
    items.forEach(item => openWithSpring(item, states.get(item)));
  }

  function queueEndCheck(force = false) {
    forceEndCheckQueued = forceEndCheckQueued || force;
    if (endCheckQueued) return;
    endCheckQueued = true;
    requestAnimationFrame(() => {
      endCheckQueued = false;
      const shouldForce = forceEndCheckQueued;
      forceEndCheckQueued = false;
      openRemainingAtEnd(shouldForce);
    });
  }

  function scheduleNavigationChecks(movement) {
    let finished = false;
    let fallbackTimer = null;
    const finish = () => {
      if (finished) return;
      finished = true;
      if (fallbackTimer !== null) window.clearTimeout(fallbackTimer);
      document.removeEventListener("scrollend", onScrollEnd);
      openAboveRevealLine();
      updateTableFades();
      syncStuckStates();
    };
    const onScrollEnd = () => {
      if (Math.abs(window.scrollY - movement.targetTop) <= 1) finish();
    };

    if (!movement || !movement.moved || movement.behavior === "instant") {
      requestAnimationFrame(finish);
      return;
    }
    if ("onscrollend" in document) {
      document.addEventListener("scrollend", onScrollEnd);
    } else {
      fallbackTimer = window.setTimeout(finish, 240);
    }
  }

  items.forEach((item, index) => {
    const panel = item.querySelector(".detail-panel");
    const summary = item.querySelector("summary");
    const maxHeight = panel.scrollHeight;
    const shouldOpen = index <= initialIndex;
    const state = {
      x: shouldOpen ? maxHeight : 0,
      v: 0,
      target: shouldOpen ? maxHeight : 0,
      maxHeight,
      targetOpen: shouldOpen,
      raf: null
    };
    states.set(item, state);
    item.open = shouldOpen;
    summary.setAttribute("aria-expanded", String(shouldOpen));
    summary.addEventListener("click", event => {
      event.preventDefault();
      if (event.detail > 1) return;
      const selection = window.getSelection();
      if (event.detail > 0 && selection?.isCollapsed === false && summary.contains(selection.anchorNode)) return;
      initialHashSettled = true;
      userScrollIntent = false;
      const movement = openThrough(index, {
        updateAddress: true,
        scrollBehavior: reducedMotion.matches ? "instant" : "smooth"
      });
      scheduleNavigationChecks(movement);
    });
    item.addEventListener("beforematch", () => openThrough(index));
    item.addEventListener("toggle", () => {
      const current = states.get(item);
      if (item.open && !current.targetOpen) openThrough(index);
      else if (!item.open && current.targetOpen) openImmediately(item, current);
    });
  });

  root.dataset.enhanced = "true";
  measureSummaryHeights();
  openAboveRevealLine();
  if (initialHashItem) scheduleNavigationChecks(scrollToSection(initialHashItem, "instant"));
  const initialHashScrollY = window.scrollY;
  updateTableFades();
  syncStuckStates();

  const themeButton = document.getElementById("theme-toggle");
  function updateThemePressed() {
    const dark = root.dataset.theme
      ? root.dataset.theme === "dark"
      : window.matchMedia("(prefers-color-scheme: dark)").matches;
    themeButton.setAttribute("aria-pressed", String(dark));
  }
  const storedTheme = localStorage.getItem("index-theme");
  if (storedTheme === "light" || storedTheme === "dark") root.dataset.theme = storedTheme;
  updateThemePressed();
  themeButton.addEventListener("click", () => {
    const current = root.dataset.theme || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    root.dataset.theme = current === "dark" ? "light" : "dark";
    localStorage.setItem("index-theme", root.dataset.theme);
    updateThemePressed();
  });

  const stickyObserver = new IntersectionObserver(() => {
    syncStuckStates();
  }, { root: null, threshold: 0 });
  items.forEach(item => stickyObserver.observe(item.querySelector(".stuck-sentinel")));

  tableScrolls.forEach(tableScroll => {
    tableScroll.addEventListener("scroll", () => updateTableFade(tableScroll), { passive: true });
  });

  function markScrollIntent() {
    initialHashSettled = true;
    userScrollIntent = true;
    queueEndCheck();
  }
  window.addEventListener("wheel", markScrollIntent, { passive: true });
  window.addEventListener("touchmove", markScrollIntent, { passive: true });
  window.addEventListener("pointerdown", markScrollIntent, { passive: true });
  let pressStartedOnSummary = false;
  document.addEventListener("mousedown", event => {
    if (event.detail === 1) pressStartedOnSummary = Boolean(event.target.closest(".index-summary"));
    else if (pressStartedOnSummary) event.preventDefault();
  });
  window.addEventListener("keydown", event => {
    if (["ArrowDown", "ArrowUp", "PageDown", "PageUp", "Home", "End", " "].includes(event.key)) {
      markScrollIntent();
    }
  });

  window.addEventListener("scroll", () => {
    openRowsCrossingRevealLine();
    syncStuckStates();
    queueEndCheck();
  }, { passive: true });

  function refreshPanelMeasurements() {
    items.forEach(item => {
      const state = states.get(item);
      const panel = item.querySelector(".detail-panel");
      const measuredHeight = measurePanelHeight(item);
      state.maxHeight = measuredHeight;
      state.target = state.targetOpen ? measuredHeight : 0;
      if (state.raf === null) {
        state.x = state.target;
        state.v = 0;
        panel.style.removeProperty("--panel-height");
      }
    });
  }

  function refreshLayoutMeasurements() {
    measureSummaryHeights();
    refreshPanelMeasurements();
    openAboveRevealLine();
    updateTableFades();
    syncStuckStates();
    queueEndCheck();
  }

  window.addEventListener("resize", refreshLayoutMeasurements);
  window.addEventListener("hashchange", () => {
    initialHashSettled = true;
    const target = items.find(item => item.id === window.location.hash.slice(1));
    if (!target) return;
    const movement = openThrough(items.indexOf(target), { scrollBehavior: "instant" });
    scheduleNavigationChecks(movement);
  });

  document.fonts.ready.then(() => {
    const restoreInitialHash = initialHashItem && !initialHashSettled && Math.abs(window.scrollY - initialHashScrollY) <= 1;
    initialHashSettled = true;
    refreshLayoutMeasurements();
    if (restoreInitialHash) scheduleNavigationChecks(scrollToSection(initialHashItem, "instant"));
  });

  window.addEventListener("beforeprint", () => {
    items.forEach(item => {
      openImmediately(item, states.get(item));
      item.classList.remove("is-stuck");
    });
  });
  window.addEventListener("afterprint", () => {
    syncStuckStates();
  });
})();
  </script>
</body>
</html>

```

