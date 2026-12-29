---
title: vite-soul-ui
description: 'Vite + soul-ui alias 필수 패턴. pnpm workspace에서 soul-ui를 alias로 참조하는 Vite
  프로젝트에 적용.

  "vite", "soul-ui", "soul-dashboard", "orchestrator-dashboard", "@base-ui/react",
  "빌드 실패" 키워드로 트리거.

  '
tags: []
source_path: skills/vite-soul-ui
id: pub_836cc1802b13
category: skill
subcategory: common
updated_at: '2026-09-23T13:21:42.581Z'
---

# Vite + soul-ui alias 필수 패턴

## 적용 조건

pnpm workspace에서 `@seosoyoung/soul-ui` 소스를 `resolve.alias`로 직접 참조하는 Vite 프로젝트에 적용한다.
(`soul-dashboard`, `orchestrator-dashboard` 등)

## 문제

soul-ui 소스를 alias로 직접 참조하면 soul-ui의 peer dependency인 `@base-ui/react`를
`packages/soul-ui/node_modules/`에서 찾아야 한다.

그러나 pnpm의 node_modules 구조상 Rollup이 `packages/soul-ui/node_modules`를 자동으로 탐색하지 않아
빌드 시 `@base-ui/react` 모듈을 찾지 못하는 오류가 발생한다.

## 필수 alias 패턴

soul-ui를 alias로 참조하는 모든 Vite 프로젝트는 `@base-ui/react` alias를 반드시 포함한다:

```typescript
// vite.config.ts
resolve: {
  alias: {
    "@seosoyoung/soul-ui": resolve(__dirname, "../packages/soul-ui/src"),
    "@base-ui/react": resolve(__dirname, "../packages/soul-ui/node_modules/@base-ui/react"),
  },
},
```

`@base-ui/react` alias 없이 `@seosoyoung/soul-ui` alias만 추가하면 빌드가 실패한다.

## 타입 검증은 tsc 대신 Vite build로 수행한다

soul-ui alias 참조 시 tsc가 4000개 이상의 모듈을 처리하면서 타임아웃이 발생한다.

```bash
# ❌ tsc 타임아웃
npx tsc --noEmit -p tsconfig.json

# ✅ vite build로 타입 오류도 검증
node "{vite 절대경로}/bin/vite.js" build --config vite.config.ts
```

## worktree에서 vite build 실행

`worktree-manager` 스킬을 읽고 create_worktree MCP를 사용한다. 의존성 공유가 적절하면 setup=shared_dependencies로 생성하고 연결 결과를 확인한다. 패키지 변경 시에는 setup=none과 워크트리 내부 독립 설치를 사용한다.

반환된 path가 실제 작업 경로다. 기존 스크립트나 수작업 링크 fallback으로 우회하지 않는다.

### subshell로 빌드 실행

```bash
VITE_JS="$(realpath .projects/{repo}/node_modules/.pnpm/vite@{버전}/node_modules/vite/bin/vite.js)"
bash -c "cd {반환된-worktree-path}/{package-dir} && node '$VITE_JS' build 2>&1"
```

정리는 스킬의 remove_worktree MCP를 사용한다. 원본 dependency와 브랜치는 보존하며, 직접 설치한 파일 때문에 거절되면 보존 여부부터 확인한다.

## 체크리스트

- [ ] `resolve.alias`에 `@seosoyoung/soul-ui` + `@base-ui/react` alias 함께 추가
- [ ] 빌드 검증은 `vite build`로 수행 (tsc --noEmit 금지)
- [ ] soul-ui의 다른 peer dependency가 추가되면 동일 패턴으로 alias 추가

