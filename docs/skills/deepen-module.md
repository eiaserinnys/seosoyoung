---
title: deepen-module
description: '모듈의 깊이를 평가하고 개선 전략을 제시한다. design-principles.md §1(깊이), §2(분리 기준), §10(테스트
  표면)의 구체적 판단이 필요할 때 호출한다. "이 모듈을 분리해야 하는가", "어떻게 깊게 만드는가", "테스트가 왜 어려운가"에 답한다.

  '
tags: []
source_path: skills/deepen-module
id: pub_f975f1e710b9
category: skill
subcategory: common
updated_at: '2026-11-26T04:12:53.485Z'
---

# 모듈 깊이 평가

design-principles.md가 "좋은 모듈이란 무엇인가"를 정의한다. 이 스킬은 "지금 이 모듈을 어떻게 판단하고 개선하는가"를 안내한다.

## 호출 시점

- 모듈이 500줄을 초과하여 분할이 필요할 때 (module-size-limit.md 연계)
- 코드 리뷰에서 얕은 모듈 징후가 발견될 때
- 테스트 작성 시 내부 구현에 의존해야만 가능할 때
- 새 기능 구현에서 모듈 경계를 결정해야 할 때

## Phase 1: 진단

design-principles.md §1~§2의 검증 도구를 대상 모듈에 적용한다:

- **얕은 모듈 징후**(§1) 3가지 중 하나라도 해당 → Phase 2로 진행
- **삭제 테스트**(§2): 복잡성이 사라지면 → pass-through, 합쳐라. 흩어지면 → Phase 2
- **두 구현 검증**(§2): 구현 1개뿐 → 추상화 제거. 2개 이상 → Phase 2

두 구현이 존재하더라도 호출자 복잡도가 줄지 않으면 seam이 아니라 잘못된 분리다.
이때는 Phase 2로 진행하되 분류를 In-process로 시작한다.

## Phase 2: 의존성 분류

개선 전략은 의존성 종류에 따라 달라진다. 대상 모듈의 외부 의존성을 분류한다.

| 분류 | 특징 | 예시 | 전략 |
|------|------|------|------|
| **In-process** | 순수 계산, I/O 없음 | 파서, 상태 변환 | 합쳐서 직접 테스트 |
| **Local-sub** | 로컬 대체물 존재 | DB→SQLite, FS→인메모리 | 내부 seam + 대체물 테스트 |
| **Remote-owned** | 자체 서비스 간 통신 | 내부 API, 마이크로서비스 | port + adapter (HTTP/인메모리) |
| **True-external** | 제3자 서비스 | Stripe, Slack API | port + mock adapter |

## Phase 3: 개선

### In-process

얕은 모듈들을 하나의 깊은 모듈로 합친다. 통합 인터페이스를 통해 테스트한다.
합친 모듈의 공개 인터페이스는 호출자가 내부 단계를 몰라도 되도록, 단일 진입점으로 설계한다.

### Local-substitutable

모듈 **내부**에 seam을 둔다. 공개 인터페이스에는 노출하지 않는다. 테스트는 대체물을 사용하되 공개 인터페이스를 통해 검증한다.

### Remote-owned / True-external

공개 인터페이스에 port를 정의하고, 구현을 주입한다.

```python
# port (인터페이스)
class PaymentGateway(Protocol):
    async def charge(self, amount: int, currency: str) -> ChargeResult: ...

# 깊은 모듈이 port를 주입받는다
class OrderService:
    def __init__(self, gateway: PaymentGateway): ...
```

프로덕션은 HTTP adapter, 테스트는 인메모리 adapter.

## Phase 4: 확인과 테스트 정리

1. 합치기 전에 바뀔 경로를 직접 실행해 지금 동작을 남기고, 합친 뒤 같은 실행으로 동작이 같은지 본다 (verification.md)
2. 기존 얕은 모듈의 테스트 가운데 새 인터페이스로 관찰할 수 있는 동작은 새 인터페이스로 옮기고, 사라진 내부를 고정하던 테스트는 같은 PR 안에서 삭제한다. 새 테스트는 위임문이 요구할 때만 쓴다
3. 테스트가 내부 상태를 확인해야 하면 모듈 형태가 아직 잘못된 것이다 (§10)

## 주의

- 실제 리팩토링은 git-workflow.md와 verification.md 절차를 따른다
- 한 번에 여러 모듈을 동시에 깊게 만들지 않는다

