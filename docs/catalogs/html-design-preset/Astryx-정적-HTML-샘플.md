---
title: Astryx 정적 HTML 샘플
description: ''
tags:
- skill-resource
- html-publish
- astryx
- sample
source_path: catalogs/html-design-preset/CATALOG.md/Astryx 정적 HTML 샘플
id: pub_e2bc2d1ae56a
category: catalog
subcategory: common
updated_at: '2026-11-19T23:18:15.261Z'
---

# Astryx 정적 HTML 샘플

단일 파일 보고서용 최소 샘플이다. Raw 값은 `:root` token layer에만 두고, 본문 컴포넌트 CSS는 token variable을 사용한다.

타이포그래피 기준 (2026-07-09 갱신):
- 폰트 스택은 Pretendard Variable(CDN) 1순위 + 애플 시스템 스택 폴백. 한글 문서에서 전 플랫폼 애플 계열 룩을 보장한다.
- font-size raw 값도 `:root` 토큰에만 둔다. 본문 16px 이상, 어떤 텍스트도 13px(`--font-size-caption`) 미만 금지.
- 컴포넌트 CSS에 `.78rem`, `.74rem` 같은 12px 미만 rem 값을 직접 쓰지 않는다.

스크롤 영역 기준 (2026-07-09 갱신):
- 사이드 내비게이션은 sticky로 고정한다 (`position: sticky; top: 0; align-self: start; height: 100vh; overflow-y: auto`). `align-self: start`가 없으면 grid stretch 때문에 sticky가 동작하지 않는다.
- 모바일 단일 컬럼에서는 sticky를 해제한다. 상세 규칙은 html-make 카드의 `스크롤 영역 설계` 절 참조.

```html
<!doctype html>
<html lang="ko" data-design="astryx" data-theme="light" data-astryx-theme="neutral">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Astryx Static Report</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <style>
    :root {
      color-scheme: light;
      --color-background-body: #f7f7f5;
      --color-background-surface: #ffffff;
      --color-background-muted: #f0f0ed;
      --color-text-primary: #181816;
      --color-text-secondary: #65645f;
      --color-text-inverse: #ffffff;
      --color-border: #deddd8;
      --color-accent: #255edb;
      --color-accent-soft: #e7efff;
      --spacing-2: 8px;
      --spacing-3: 12px;
      --spacing-4: 16px;
      --spacing-6: 24px;
      --spacing-8: 32px;
      --radius-small: 6px;
      --radius-container: 8px;
      --shadow-low: 0 1px 2px rgb(24 24 22 / 8%);
      --font-body: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, "Apple SD Gothic Neo", "Segoe UI", "Malgun Gothic", sans-serif;
      --font-size-body: 16px;      /* 본문 기본 (웹 권장 최소) */
      --font-size-reading: 18px;   /* 낭독용·긴 읽기 본문 */
      --font-size-content: 15px;   /* 표 셀·보조 본문 */
      --font-size-small: 14px;     /* 캡션·설명 */
      --font-size-caption: 13px;   /* 배지·라벨 하한 — 이보다 작게 쓰지 않는다 */
    }

    [data-theme="dark"] {
      color-scheme: dark;
      --color-background-body: #111210;
      --color-background-surface: #1a1b18;
      --color-background-muted: #24251f;
      --color-text-primary: #f4f3ef;
      --color-text-secondary: #bbb8ad;
      --color-border: #38392f;
      --color-accent: #8bb3ff;
      --color-accent-soft: #172844;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      background: var(--color-background-body);
      color: var(--color-text-primary);
      font-family: var(--font-body);
      font-size: var(--font-size-body);
      line-height: 1.55;
    }

    .astryx-shell {
      display: grid;
      grid-template-columns: minmax(220px, 260px) minmax(0, 1fr);
      min-height: 100vh;
    }

    .astryx-nav {
      border-right: 1px solid var(--color-border);
      background: var(--color-background-surface);
      padding: var(--spacing-8) var(--spacing-6);
      /* 방향타 영역: 본문 스크롤과 무관하게 고정, 내용이 넘치면 자체 스크롤 */
      position: sticky;
      top: 0;
      align-self: start;
      height: 100vh;
      overflow-y: auto;
    }

    .astryx-main {
      width: min(1120px, 100%);
      padding: var(--spacing-8);
    }

    .astryx-section { margin-bottom: var(--spacing-8); }

    .astryx-card,
    .astryx-table-wrap,
    .astryx-diagram {
      border: 1px solid var(--color-border);
      border-radius: var(--radius-container);
      background: var(--color-background-surface);
      box-shadow: var(--shadow-low);
    }

    .astryx-card { padding: var(--spacing-4); }
    .astryx-muted { color: var(--color-text-secondary); font-size: var(--font-size-small); }

    .astryx-badge {
      display: inline-flex;
      align-items: center;
      min-height: 24px;
      padding: 0 var(--spacing-2);
      border-radius: 999px;
      background: var(--color-accent-soft);
      color: var(--color-accent);
      font-size: var(--font-size-caption);
      font-weight: 700;
    }

    .astryx-table-wrap { overflow: auto; }
    table { width: 100%; border-collapse: collapse; }
    th, td { padding: var(--spacing-3) var(--spacing-4); border-bottom: 1px solid var(--color-border); text-align: left; font-size: var(--font-size-content); }
    th { color: var(--color-text-secondary); font-size: var(--font-size-caption); text-transform: uppercase; }

    @media (max-width: 840px) {
      .astryx-shell { grid-template-columns: 1fr; }
      /* 모바일 단일 컬럼: 상단 배치로 전환, 화면 점유 방지를 위해 고정 해제 */
      .astryx-nav { border-right: 0; border-bottom: 1px solid var(--color-border); padding: var(--spacing-4); position: static; height: auto; overflow-y: visible; }
      .astryx-main { padding: var(--spacing-6) var(--spacing-4); }
    }
  </style>
</head>
<body>
  <div class="astryx-shell">
    <nav class="astryx-nav" aria-label="Report sections">
      <strong>Astryx Report</strong>
      <p class="astryx-muted">Static compatibility template</p>
      <a href="#summary" aria-current="page">Summary</a>
      <a href="#checklist">Checklist</a>
      <a href="#flow">Flow</a>
    </nav>

    <main class="astryx-main">
      <header class="astryx-section">
        <h1>Astryx Static Report</h1>
        <p class="astryx-muted">Use tokenized surfaces, tables, badges, and visual diagrams.</p>
      </header>

      <section class="astryx-section" id="summary">
        <h2>Summary</h2>
        <article class="astryx-card">
          <span class="astryx-badge">Design</span>
          <h3>Token first</h3>
          <p class="astryx-muted">Component CSS reads from semantic variables.</p>
        </article>
      </section>

      <section class="astryx-section" id="checklist">
        <h2>Checklist</h2>
        <div class="astryx-table-wrap">
          <table>
            <thead><tr><th>Item</th><th>Rule</th><th>Status</th></tr></thead>
            <tbody>
              <tr><td>Theme</td><td>Raw values only in root tokens.</td><td><span class="astryx-badge">Ready</span></td></tr>
              <tr><td>Typography</td><td>Body 16px+, nothing below 13px, sizes via tokens.</td><td><span class="astryx-badge">Ready</span></td></tr>
              <tr><td>Scroll</td><td>Sticky nav; only main scrolls; tables scroll in wrapper.</td><td><span class="astryx-badge">Ready</span></td></tr>
              <tr><td>Diagram</td><td>Use SVG or HTML, not ASCII art.</td><td><span class="astryx-badge">Ready</span></td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="astryx-section" id="flow">
        <h2>Flow</h2>
        <div class="astryx-diagram">
          <svg viewBox="0 0 600 120" role="img" aria-label="Draft review publish flow">
            <defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="var(--color-accent)"></path></marker></defs>
            <g fill="var(--color-background-muted)" stroke="var(--color-border)" stroke-width="2">
              <rect x="24" y="32" width="140" height="56" rx="8"></rect>
              <rect x="230" y="32" width="140" height="56" rx="8"></rect>
              <rect x="436" y="32" width="140" height="56" rx="8"></rect>
            </g>
            <g stroke="var(--color-accent)" stroke-width="3" marker-end="url(#arrow)">
              <line x1="174" y1="60" x2="220" y2="60"></line>
              <line x1="380" y1="60" x2="426" y2="60"></line>
            </g>
            <g fill="var(--color-text-primary)" font-family="var(--font-body)" font-weight="700" font-size="15">
              <text x="94" y="65" text-anchor="middle">Draft</text>
              <text x="300" y="65" text-anchor="middle">Review</text>
              <text x="506" y="65" text-anchor="middle">Publish</text>
            </g>
          </svg>
        </div>
      </section>
    </main>
  </div>
</body>
</html>
```

