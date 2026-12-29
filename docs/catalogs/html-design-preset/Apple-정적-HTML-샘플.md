---
title: Apple 정적 HTML 샘플
description: ''
tags:
- skill-resource
- html-publish
- html-make
- apple
- sample
source_path: catalogs/html-design-preset/CATALOG.md/Apple 정적 HTML 샘플
id: pub_48cb48c875d8
category: catalog
subcategory: common
updated_at: '2026-11-19T23:18:15.168Z'
---

# Apple 정적 HTML 샘플

단일 파일 보고서용 Apple 프리셋 출발점이다.

- 루트 식별자는 data-design="apple"이다.
- 원문의 Apple motion, material, typography 원칙을 보존한다.
- 재사용 값은 root token layer에 둔다.
- 반투명 재질은 navigation 같은 기능성 floating layer에만 사용한다.
- 기본 CSS는 불투명 surface로 동작하고 지원 브라우저에서만 blur를 강화한다.
- system dark mode, reduced motion, reduced transparency, increased contrast, forced colors를 처리한다.
- 모든 텍스트는 13px 이상이다.
- JavaScript가 실패해도 본문과 anchor navigation은 유지된다.

~~~html
<!doctype html>
<html lang="ko" data-design="apple">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <title>Apple Static Report</title>
  <meta name="description" content="Apple 디자인 원칙을 적용한 정적 보고서">
  <meta property="og:title" content="결정을 빠르게 읽고, 즉시 움직이는 보고서">
  <meta property="og:description" content="Apple 디자인 원칙을 적용한 정적 보고서">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="ko_KR">
  <meta name="twitter:card" content="summary">
  <meta name="robots" content="noindex, nofollow">

  <meta name="theme-color" content="#f5f5f7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">

  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">

  <style>
    :root {
      color-scheme: light;
      --apple-bg: #f5f5f7;
      --apple-surface: #ffffff;
      --apple-surface-muted: #f2f2f7;
      --apple-material: rgb(255 255 255 / 72%);
      --apple-label: #1d1d1f;
      --apple-label-secondary: #6e6e73;
      --apple-label-tertiary: #86868b;
      --apple-label-inverse: #ffffff;
      --apple-separator: rgb(0 0 0 / 12%);
      --apple-separator-strong: rgb(0 0 0 / 24%);
      --apple-accent: #0071e3;
      --apple-accent-hover: #0077ed;
      --apple-accent-soft: rgb(0 113 227 / 10%);
      --apple-focus: rgb(0 113 227 / 42%);
      --apple-success: #248a3d;
      --apple-warning: #9a6700;

      --apple-font:
        "Pretendard Variable",
        Pretendard,
        -apple-system,
        BlinkMacSystemFont,
        system-ui,
        "Apple SD Gothic Neo",
        "Segoe UI",
        "Malgun Gothic",
        sans-serif;

      --apple-display: clamp(2.5rem, 7vw, 4rem);
      --apple-title-1: clamp(2rem, 5vw, 3rem);
      --apple-title-2: 1.5rem;
      --apple-body: 1.0625rem;
      --apple-reading: 1.125rem;
      --apple-content: 0.9375rem;
      --apple-small: 0.875rem;
      --apple-caption: 0.8125rem;

      --apple-space-1: 0.25rem;
      --apple-space-2: 0.5rem;
      --apple-space-3: 0.75rem;
      --apple-space-4: 1rem;
      --apple-space-6: 1.5rem;
      --apple-space-8: 2rem;
      --apple-space-12: 3rem;
      --apple-space-16: 4rem;

      --apple-radius-control: 0.625rem;
      --apple-radius-card: 1.125rem;
      --apple-radius-panel: 1.5rem;
      --apple-radius-pill: 999px;

      --apple-shadow-low:
        0 1px 2px rgb(0 0 0 / 6%),
        0 4px 14px rgb(0 0 0 / 5%);
      --apple-shadow-medium: 0 12px 40px rgb(0 0 0 / 12%);
      --apple-blur: 1.25rem;
      --apple-saturation: 180%;
      --apple-content-width: 72rem;
      --apple-nav-width: 16rem;
      --apple-control-height: 2.75rem;
      --apple-ease: cubic-bezier(0.16, 1, 0.3, 1);
    }

    :root[data-theme="dark"] {
      color-scheme: dark;
      --apple-bg: #000000;
      --apple-surface: #1d1d1f;
      --apple-surface-muted: #2c2c2e;
      --apple-material: rgb(28 28 30 / 72%);
      --apple-label: #f5f5f7;
      --apple-label-secondary: #a1a1a6;
      --apple-label-tertiary: #8e8e93;
      --apple-separator: rgb(255 255 255 / 16%);
      --apple-separator-strong: rgb(255 255 255 / 30%);
      --apple-accent: #2997ff;
      --apple-accent-hover: #40a9ff;
      --apple-accent-soft: rgb(41 151 255 / 16%);
      --apple-focus: rgb(41 151 255 / 52%);
      --apple-success: #30d158;
      --apple-warning: #ffd60a;
    }

    @media (prefers-color-scheme: dark) {
      :root:not([data-theme]) {
        color-scheme: dark;
        --apple-bg: #000000;
        --apple-surface: #1d1d1f;
        --apple-surface-muted: #2c2c2e;
        --apple-material: rgb(28 28 30 / 72%);
        --apple-label: #f5f5f7;
        --apple-label-secondary: #a1a1a6;
        --apple-label-tertiary: #8e8e93;
        --apple-separator: rgb(255 255 255 / 16%);
        --apple-separator-strong: rgb(255 255 255 / 30%);
        --apple-accent: #2997ff;
        --apple-accent-hover: #40a9ff;
        --apple-accent-soft: rgb(41 151 255 / 16%);
        --apple-focus: rgb(41 151 255 / 52%);
        --apple-success: #30d158;
        --apple-warning: #ffd60a;
      }
    }

    * { box-sizing: border-box; }

    html {
      min-width: 20rem;
      scroll-behavior: smooth;
      background: var(--apple-bg);
    }

    body {
      margin: 0;
      min-height: 100vh;
      background:
        radial-gradient(circle at 12% 4%, var(--apple-accent-soft), transparent 28rem),
        var(--apple-bg);
      color: var(--apple-label);
      font-family: var(--apple-font);
      font-size: var(--apple-body);
      font-optical-sizing: auto;
      line-height: 1.53;
      word-break: keep-all;
      overflow-wrap: break-word;
    }

    a { color: var(--apple-accent); text-underline-offset: 0.18em; }
    button, a { -webkit-tap-highlight-color: transparent; }
    button { font: inherit; }
    :focus-visible { outline: 3px solid var(--apple-focus); outline-offset: 3px; }

    .apple-skip {
      position: fixed;
      z-index: 100;
      top: var(--apple-space-4);
      left: var(--apple-space-4);
      padding: var(--apple-space-3) var(--apple-space-4);
      border-radius: var(--apple-radius-control);
      background: var(--apple-label);
      color: var(--apple-bg);
      transform: translateY(-200%);
    }

    .apple-skip:focus { transform: translateY(0); }

    .apple-page {
      display: grid;
      grid-template-columns: minmax(14rem, var(--apple-nav-width)) minmax(0, 1fr);
      column-gap: var(--apple-space-8);
      row-gap: var(--apple-space-12);
      width: min(
        calc(100% - 2 * var(--apple-space-6)),
        calc(var(--apple-content-width) + var(--apple-nav-width) + var(--apple-space-8))
      );
      margin-inline: auto;
      padding-block: var(--apple-space-6) var(--apple-space-16);
    }

    .apple-material {
      background: var(--apple-surface);
      border: 1px solid var(--apple-separator);
    }

    @supports (
      (backdrop-filter: blur(1px)) or
      (-webkit-backdrop-filter: blur(1px))
    ) {
      .apple-material {
        background: var(--apple-material);
        backdrop-filter: blur(var(--apple-blur)) saturate(var(--apple-saturation));
        -webkit-backdrop-filter: blur(var(--apple-blur)) saturate(var(--apple-saturation));
      }
    }

    .apple-nav {
      grid-column: 1;
      grid-row: 2;
      position: sticky;
      top: var(--apple-space-6);
      align-self: start;
      max-height: calc(100vh - 2 * var(--apple-space-6));
      overflow-y: auto;
      padding: var(--apple-space-6);
      border-radius: var(--apple-radius-panel);
      box-shadow: var(--apple-shadow-medium);
    }

    .apple-brand {
      display: block;
      margin-bottom: var(--apple-space-1);
      font-size: var(--apple-body);
      font-weight: 700;
      letter-spacing: -0.01em;
    }

    .apple-muted {
      color: var(--apple-label-secondary);
      font-size: var(--apple-small);
      line-height: 1.45;
    }

    .apple-nav-list {
      display: grid;
      gap: var(--apple-space-2);
      margin: var(--apple-space-6) 0;
      padding: 0;
      list-style: none;
    }

    .apple-nav-link {
      display: flex;
      align-items: center;
      min-height: var(--apple-control-height);
      margin-inline: calc(-1 * var(--apple-space-3));
      padding-inline: var(--apple-space-3);
      border-radius: var(--apple-radius-control);
      color: var(--apple-label-secondary);
      font-size: var(--apple-content);
      font-weight: 600;
      text-decoration: none;
      transition:
        background-color 180ms var(--apple-ease),
        color 180ms var(--apple-ease),
        transform 100ms ease-out;
    }

    .apple-nav-link:hover,
    .apple-nav-link[aria-current="page"] {
      background: var(--apple-accent-soft);
      color: var(--apple-accent);
    }

    .apple-nav-link:active { transform: scale(0.98); }

    .apple-main {
      grid-column: 2;
      grid-row: 2;
      min-width: 0;
    }

    .apple-section { margin-bottom: var(--apple-space-12); scroll-margin-top: var(--apple-space-6); }

    .apple-hero {
      grid-column: 1 / -1;
      margin-bottom: 0;
      padding: var(--apple-space-16) 0 var(--apple-space-12);
      padding-inline-start: calc(var(--apple-nav-width) + var(--apple-space-8));
    }

    .apple-eyebrow,
    .apple-badge {
      display: inline-flex;
      align-items: center;
      min-height: 1.75rem;
      padding-inline: var(--apple-space-3);
      border-radius: var(--apple-radius-pill);
      background: var(--apple-accent-soft);
      color: var(--apple-accent);
      font-size: var(--apple-caption);
      font-weight: 700;
      letter-spacing: 0.01em;
    }

    h1, h2, h3, p { margin-top: 0; }

    h1 {
      max-width: 14ch;
      margin-bottom: var(--apple-space-6);
      font-size: var(--apple-display);
      font-weight: 750;
      line-height: 1.04;
      letter-spacing: -0.03em;
      text-wrap: balance;
    }

    h2 {
      margin-bottom: var(--apple-space-4);
      font-size: var(--apple-title-1);
      font-weight: 720;
      line-height: 1.08;
      letter-spacing: -0.025em;
      text-wrap: balance;
    }

    h3 {
      margin-bottom: var(--apple-space-2);
      font-size: var(--apple-title-2);
      font-weight: 700;
      line-height: 1.22;
      letter-spacing: -0.015em;
    }

    .apple-lede {
      max-width: 42rem;
      margin-bottom: var(--apple-space-8);
      color: var(--apple-label-secondary);
      font-size: var(--apple-reading);
      line-height: 1.65;
    }

    .apple-actions {
      display: flex;
      flex-wrap: wrap;
      gap: var(--apple-space-3);
    }

    .apple-button {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: var(--apple-control-height);
      padding-inline: var(--apple-space-4);
      border: 1px solid transparent;
      border-radius: var(--apple-radius-pill);
      background: var(--apple-accent);
      color: var(--apple-label-inverse);
      font-size: var(--apple-content);
      font-weight: 700;
      line-height: 1;
      text-decoration: none;
      cursor: pointer;
      touch-action: manipulation;
      transition:
        transform 100ms ease-out,
        background-color 180ms var(--apple-ease),
        opacity 180ms linear;
    }

    .apple-button:hover { background: var(--apple-accent-hover); }
    .apple-button:active { transform: scale(0.97); }

    .apple-button--secondary {
      border-color: var(--apple-separator);
      background: var(--apple-surface);
      color: var(--apple-label);
    }

    .apple-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: var(--apple-space-4);
    }

    .apple-card,
    .apple-table-wrap,
    .apple-diagram {
      border: 1px solid var(--apple-separator);
      border-radius: var(--apple-radius-card);
      background: var(--apple-surface);
      box-shadow: var(--apple-shadow-low);
    }

    .apple-card { padding: var(--apple-space-6); }
    .apple-card p { margin-bottom: 0; }
    .apple-value {
      display: block;
      margin-block: var(--apple-space-2);
      font-size: var(--apple-title-1);
      font-weight: 750;
      line-height: 1.05;
      letter-spacing: -0.025em;
    }

    .apple-table-wrap { overflow-x: auto; }
    table { width: 100%; min-width: 42rem; border-collapse: collapse; }

    caption {
      padding: var(--apple-space-4) var(--apple-space-6);
      color: var(--apple-label-secondary);
      font-size: var(--apple-small);
      font-weight: 600;
      text-align: left;
    }

    th, td {
      padding: var(--apple-space-3) var(--apple-space-4);
      border-bottom: 1px solid var(--apple-separator);
      font-size: var(--apple-content);
      line-height: 1.5;
      text-align: left;
      vertical-align: top;
    }

    th {
      color: var(--apple-label-secondary);
      font-size: var(--apple-caption);
      font-weight: 700;
    }

    tbody tr:last-child td { border-bottom: 0; }
    .apple-badge--success { color: var(--apple-success); }
    .apple-badge--warning { color: var(--apple-warning); }

    .apple-diagram {
      overflow: hidden;
      padding: var(--apple-space-6);
      border-radius: var(--apple-radius-panel);
    }

    .apple-diagram svg {
      display: block;
      width: 100%;
      height: auto;
      min-height: 11rem;
    }

    .apple-node {
      fill: var(--apple-surface-muted);
      stroke: var(--apple-separator-strong);
      stroke-width: 1.5;
    }

    .apple-line {
      fill: none;
      stroke: var(--apple-accent);
      stroke-width: 3;
      stroke-linecap: round;
    }

    .apple-label {
      fill: var(--apple-label);
      font-family: var(--apple-font);
      font-size: var(--apple-content);
      font-weight: 700;
    }

    .apple-details { border-top: 1px solid var(--apple-separator); }
    .apple-details:last-child { border-bottom: 1px solid var(--apple-separator); }

    .apple-details summary {
      padding-block: var(--apple-space-4);
      font-size: var(--apple-body);
      font-weight: 700;
      cursor: pointer;
    }

    .apple-footer {
      padding-top: var(--apple-space-8);
      border-top: 1px solid var(--apple-separator);
      color: var(--apple-label-tertiary);
      font-size: var(--apple-small);
    }

    html[data-reduce-transparency="true"] .apple-material {
      background: var(--apple-surface);
      backdrop-filter: none;
      -webkit-backdrop-filter: none;
    }

    @media (prefers-reduced-transparency: reduce) {
      .apple-material {
        background: var(--apple-surface);
        backdrop-filter: none;
        -webkit-backdrop-filter: none;
      }
    }

    @media (prefers-contrast: more) {
      :root { --apple-separator: var(--apple-separator-strong); }
      .apple-material, .apple-card, .apple-table-wrap, .apple-diagram {
        background: var(--apple-surface);
        box-shadow: none;
      }
    }

    @media (forced-colors: active) {
      .apple-material, .apple-card, .apple-table-wrap,
      .apple-diagram, .apple-button, .apple-badge {
        border: 1px solid CanvasText;
        box-shadow: none;
      }
      .apple-button { background: ButtonFace; color: ButtonText; }
      .apple-node { fill: Canvas; stroke: CanvasText; }
      .apple-line { stroke: LinkText; }
      .apple-label { fill: CanvasText; }
    }

    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
      .apple-nav-link, .apple-button {
        transition:
          opacity 160ms linear,
          color 120ms linear,
          background-color 120ms linear;
      }
      .apple-nav-link:active, .apple-button:active {
        transform: none;
        opacity: 0.72;
      }
    }

    @media (max-width: 56rem) {
      .apple-page {
        grid-template-columns: minmax(0, 1fr);
        width: min(calc(100% - 2 * var(--apple-space-4)), var(--apple-content-width));
        gap: var(--apple-space-6);
        padding-block: var(--apple-space-4) var(--apple-space-12);
      }
      .apple-nav,
      .apple-main {
        grid-column: auto;
        grid-row: auto;
      }
      .apple-nav {
        position: static;
        max-height: none;
        overflow-y: visible;
        padding: var(--apple-space-4);
      }
      .apple-nav-list { display: flex; flex-wrap: wrap; }
      .apple-hero {
        grid-column: auto;
        padding: var(--apple-space-8) 0 var(--apple-space-12);
      }
      .apple-grid { grid-template-columns: minmax(0, 1fr); }
    }

    @media (max-width: 36rem) {
      .apple-actions { display: grid; }
      .apple-button { width: 100%; }
      h1 { max-width: 100%; }
    }

    @media print {
      :root{--apple-print-surface:#ffffff;--apple-print-label:#000000}
      :root { color-scheme: light; }
      body { background: var(--apple-print-surface); color: var(--apple-print-label); }
      .apple-page { display: block; width: 100%; padding: 0; }
      .apple-nav, .apple-actions { display: none; }
      .apple-card, .apple-table-wrap, .apple-diagram {
        break-inside: avoid;
        box-shadow: none;
      }
    }
  </style>
</head>

<body>
  <a class="apple-skip" href="#content">본문으로 건너뛰기</a>

  <div class="apple-page">
    <header class="apple-hero apple-section" id="summary">
      <span class="apple-eyebrow">Apple design preset</span>
      <h1>결정을 빠르게 읽고,<br>즉시 움직이는 보고서</h1>
      <p class="apple-lede">
        중요한 내용은 먼저 보이고, 세부 정보는 필요할 때 열립니다.
        기능성 레이어만 떠 있으며 본문은 안정적으로 읽힙니다.
      </p>
      <div class="apple-actions">
        <a class="apple-button" href="#structure">핵심 구조 보기</a>
        <a class="apple-button apple-button--secondary" href="#flow">진행 흐름 확인</a>
      </div>
    </header>

    <nav class="apple-nav apple-material" aria-label="보고서 섹션">
      <strong class="apple-brand">Apple Report</strong>
      <p class="apple-muted">판단과 흐름을 빠르게 읽는 단일 HTML 보고서</p>

      <ul class="apple-nav-list">
        <li><a class="apple-nav-link" href="#summary" aria-current="page">개요</a></li>
        <li><a class="apple-nav-link" href="#structure">정보 구조</a></li>
        <li><a class="apple-nav-link" href="#flow">진행 흐름</a></li>
        <li><a class="apple-nav-link" href="#notes">세부 기준</a></li>
      </ul>

      <button class="apple-button apple-button--secondary" id="theme-toggle" type="button" hidden>
        테마: 시스템
      </button>
    </nav>

    <main class="apple-main" id="content">
      <section class="apple-section" id="structure" aria-labelledby="structure-title">
        <h2 id="structure-title">정보는 위계로 정리합니다</h2>
        <p class="apple-lede">
          크기, 굵기, 간격이 먼저 관계를 설명합니다.
          border와 shadow는 실제 계층이 필요한 곳에만 사용합니다.
        </p>

        <div class="apple-grid">
          <article class="apple-card">
            <span class="apple-muted">Response</span>
            <strong class="apple-value">즉시</strong>
            <p class="apple-muted">press feedback은 pointer-down부터 시작합니다.</p>
          </article>
          <article class="apple-card">
            <span class="apple-muted">Typography</span>
            <strong class="apple-value">17px</strong>
            <p class="apple-muted">본문 기준이며 어떤 글자도 13px 아래로 내려가지 않습니다.</p>
          </article>
          <article class="apple-card">
            <span class="apple-muted">Material</span>
            <strong class="apple-value">선택적</strong>
            <p class="apple-muted">반투명 재질은 navigation과 floating control에만 씁니다.</p>
          </article>
        </div>
      </section>

      <section class="apple-section" aria-labelledby="quality-title">
        <h2 id="quality-title">품질 기준</h2>
        <div class="apple-table-wrap">
          <table>
            <caption>light, dark, 접근성 환경에서 함께 확인할 항목</caption>
            <thead>
              <tr><th scope="col">항목</th><th scope="col">기준</th><th scope="col">상태</th></tr>
            </thead>
            <tbody>
              <tr>
                <td>타이포그래피</td>
                <td>크기별 tracking과 leading, 13px 하한</td>
                <td><span class="apple-badge apple-badge--success">준비</span></td>
              </tr>
              <tr>
                <td>재질</td>
                <td>불투명 기본값, 지원 브라우저에서만 blur 강화</td>
                <td><span class="apple-badge apple-badge--success">준비</span></td>
              </tr>
              <tr>
                <td>동작</td>
                <td>interruptible spring과 reduced-motion fallback</td>
                <td><span class="apple-badge apple-badge--warning">상호작용별 검증</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="apple-section" id="flow" aria-labelledby="flow-title">
        <h2 id="flow-title">들어온 길로 돌아갑니다</h2>
        <p class="apple-lede">
          진입과 이탈은 같은 공간 경로를 사용합니다.
          상태 사이의 연결이 끊기지 않아야 합니다.
        </p>

        <div class="apple-diagram">
          <svg viewBox="0 0 760 220" role="img" aria-labelledby="diagram-title diagram-description">
            <title id="diagram-title">초안, 검토, 발행의 진행 흐름</title>
            <desc id="diagram-description">
              초안에서 검토를 거쳐 발행으로 이동하며 각 단계는 이전 단계로 되돌아갈 수 있습니다.
            </desc>
            <defs>
              <marker id="apple-arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
                <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--apple-accent)"></path>
              </marker>
            </defs>
            <path class="apple-line" d="M 220 110 C 255 110 275 110 310 110" marker-end="url(#apple-arrow)"></path>
            <path class="apple-line" d="M 450 110 C 485 110 505 110 540 110" marker-end="url(#apple-arrow)"></path>
            <path class="apple-line" d="M 540 155 C 480 205 280 205 220 155" marker-end="url(#apple-arrow)"></path>
            <rect class="apple-node" x="40" y="65" width="180" height="90" rx="18"></rect>
            <rect class="apple-node" x="310" y="65" width="140" height="90" rx="18"></rect>
            <rect class="apple-node" x="540" y="65" width="180" height="90" rx="18"></rect>
            <text class="apple-label" x="130" y="116" text-anchor="middle">초안</text>
            <text class="apple-label" x="380" y="116" text-anchor="middle">검토</text>
            <text class="apple-label" x="630" y="116" text-anchor="middle">발행</text>
          </svg>
        </div>
      </section>

      <section class="apple-section" id="notes" aria-labelledby="notes-title">
        <h2 id="notes-title">필요한 만큼만 펼칩니다</h2>
        <details class="apple-details">
          <summary>왜 모든 surface를 glass로 만들지 않나요?</summary>
          <p class="apple-muted">
            material은 계층을 설명하는 기능성 레이어입니다.
            본문 전체에 반복하면 깊이의 의미와 텍스트 대비가 사라집니다.
          </p>
        </details>
        <details class="apple-details">
          <summary>reduced motion에서도 feedback이 남나요?</summary>
          <p class="apple-muted">
            spring과 큰 이동은 제거하지만 opacity, color, 상태 label은 유지합니다.
          </p>
        </details>
      </section>

      <footer class="apple-footer">
        apple-design의 디자인·동작 원리를 웹 문서에 번역한 정적 보고서 샘플입니다.
      </footer>
    </main>
  </div>

  <script>
    (() => {
      const root = document.documentElement;
      const button = document.getElementById("theme-toggle");
      const order = ["system", "light", "dark"];
      let theme = "system";

      try {
        const stored = localStorage.getItem("apple-report-theme");
        if (order.includes(stored)) theme = stored;
      } catch {}

      function applyTheme(next) {
        theme = next;
        if (theme === "system") root.removeAttribute("data-theme");
        else root.dataset.theme = theme;

        const label = { system: "시스템", light: "라이트", dark: "다크" }[theme];
        button.textContent = "테마: " + label;
        button.setAttribute("aria-label", "현재 테마 " + label + ". 다음 테마로 전환");

        try { localStorage.setItem("apple-report-theme", theme); } catch {}
      }

      button.hidden = false;
      applyTheme(theme);
      button.addEventListener("click", () => {
        const next = order[(order.indexOf(theme) + 1) % order.length];
        applyTheme(next);
      });
    })();
  </script>
</body>
</html>
~~~

## 샘플 사용 규칙

- 내용과 컴포넌트 수는 문서 목적에 맞게 줄이거나 늘린다.
- 실제 drag, sheet, carousel처럼 gesture가 있으면 CSS transition으로 대체하지 말고 Apple 디자인 시스템 카드의 spring, velocity, interruptibility 규칙을 구현한다.
- interaction이 없는 정적 보고서에 장식용 spring이나 bounce를 억지로 추가하지 않는다.
- 고정값을 컴포넌트에 흩뿌리지 않고 root token layer에서 관리한다.
- Apple과 Astryx class, token, material을 한 문서에 섞지 않는다.
- 발행 단계에서 다른 프리셋으로 교정하지 않는다.
