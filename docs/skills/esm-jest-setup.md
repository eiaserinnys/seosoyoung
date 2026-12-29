---
title: esm-jest-setup
description: 'ESM TypeScript + Jest 초기 세팅 체크리스트. 신규 ESM+TS 패키지에 jest를 추가할 때 적용.

  "jest 설정", "ESM 테스트", "ts-jest", "새 패키지 테스트", "jest.config" 키워드로 트리거.

  '
tags: []
source_path: skills/esm-jest-setup
id: pub_d04115ab30dd
category: skill
subcategory: common
updated_at: '2026-12-14T01:38:49.468Z'
---

# ESM TypeScript + Jest 초기 세팅 체크리스트

`"type": "module"` (ESM) + TypeScript + Jest 조합으로 신규 패키지를 만들거나
기존 패키지에 jest를 추가할 때 적용한다.

## 필수 세팅

### package.json

```json
{
  "type": "module",
  "scripts": {
    "test": "node --experimental-vm-modules <jest.js 절대경로>"
  },
  "devDependencies": {
    "@types/jest": "^29.0.0",
    "jest": "^29.0.0",
    "ts-jest": "^29.0.0",
    "typescript": "^5.0.0"
  }
}
```

### jest.config.json

```json
{
  "preset": "ts-jest/presets/default-esm",
  "testEnvironment": "node",
  "extensionsToTreatAsEsm": [".ts"],
  "moduleNameMapper": {
    "^(\\.{1,2}/.*)\\.js$": "$1"
  },
  "transform": {
    "^.+\\.tsx?$": ["ts-jest", { "useESM": true }]
  }
}
```

### 테스트 파일 상단: @jest/globals 명시적 import 필수

ESM 모드에서는 전역이 자동 주입되지 않는다.

```typescript
import { jest, describe, test, expect, beforeEach, afterEach } from "@jest/globals";
```

### fetch mock 타입 선언 패턴

```typescript
// eslint-disable-next-line @typescript-eslint/no-explicit-any
type AnyMock = jest.MockedFunction<(...args: any[]) => any>;

let fetchMock: AnyMock;
beforeEach(() => {
  fetchMock = jest.fn();
  global.fetch = fetchMock as unknown as typeof fetch;
});
```

### jest 실행 명령

`.bin/jest` 래퍼는 Windows bash에서 실행 불가능하다. 항상 절대경로로 실행한다.

```bash
find node_modules/.pnpm -name "jest.js" -path "*/bin/jest.js" | head -3
node --experimental-vm-modules "{절대경로}/jest.js" --config jest.config.json --rootDir .
```

## 체크리스트

- [ ] `package.json`에 `"type": "module"` 추가
- [ ] `ts-jest`, `@types/jest` devDependency 추가
- [ ] `jest.config.json`에 `ts-jest/presets/default-esm` preset 설정
- [ ] 테스트 파일 상단에 `@jest/globals` import
- [ ] fetch mock은 `AnyMock` + `as unknown as typeof fetch` 패턴
- [ ] jest 실행 시 `.bin/jest` 아닌 `jest.js` 절대경로 사용
- [ ] `"module": "NodeNext"` 사용 시 모든 relative import에 `.js` 확장자 필수

