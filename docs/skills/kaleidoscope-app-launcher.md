---
title: kaleidoscope-app-launcher
description: 'kaleidoscope 앱이 앱 열기 격자에 보일 아이콘(유리 타일 생성 스크립트)과 숫자 배지, 정적 스토어를 읽어 앱을
  설치하고 지우는 스토어형 앱의 선언 절차. kaleidoscope-app 5단계에서 부르며, 앱 아이콘을 만들거나 바꿀 때, 배지를 달 때 사용한다.
  앱을 공개 스토어에 PR로 올리고 승인하는 일은 kaleidoscope-store다.

  '
tags:
- skill
- common-skill
- kaleidoscope-app-launcher
- skill-body
source_path: skills/kaleidoscope-app-launcher
id: pub_e2f12deb6214
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.657Z'
---

# kaleidoscope 앱 아이콘, 배지, 스토어 읽기

앱 열기 격자 표시(아이콘, 숫자 배지)와 정적 스토어 읽기/설치/삭제 앱 선언 정본이다(`kaleidoscope-app` 5단계에서 호출). 공개 스토어 PR 출품/승인은 `kaleidoscope-store`가 맡는다. 아이콘 스크립트는 `skills/kaleidoscope-app/scripts/`에 있다.

## 1. 앱 아이콘 (블록 세트 26)

최상위 선택 필드 `icon: { "asset": "아이디", "version": 1 }`으로 `assets`의 동일 id/판 자산(`svg`, `png`, `webp`)을 가리킨다. `requires.blocks >= 26`, `requires.modules.assets >= 1` 필요(v0.6.33+). 미선언 시 쉘 대체 아이콘(네모 4칸)이 그려지므로 새 앱에는 아이콘을 단다. 오류 코드: `APP_ICON_ASSET_UNDECLARED`, `APP_ICON_VERSION_MISMATCH`, `ASSET_APP_ICON_FORMAT_INVALID`.

모든 앱 아이콘은 「유리 타일」(선택 색 대각 그라디언트 둥근 타일 1024 단위, 모서리 230, 윗면 빛 + 가운데 흰 그림)로 아래 스크립트로 생성한다(약 0.04달러/회).

```bash
S="$AGENT_COMMON_FILES_DIR/skills/kaleidoscope-app/scripts/app_icon.py"
python3 "$S" --list-hues
python3 "$S" --what "social media mention inbox for replies" --motif "a rounded speech bubble containing an @ sign" --hue sky --out /abs/mentions-icon.svg --keep-raw
```

- `--what`(앱 기능), `--motif`(단순하고 굵은 단일 그림 영문 묘사, 글자/숫자/네모 격자 금지; 선 그림은 `scale` 반영 선 굵기 ~70 단위 유지, 가늘면 `drawn with very thick bold strokes` 추가 또는 `stroke-width` 상향).
- `--hue`: 12결 중 같은 구역(기본 앱, 내 앱) 미사용 색 선택(배정 표: 앱 디자인 지침 14절).
- 32px(격자)와 14px(창 머리)의 밝음/어두움에서 식별성을 확인한다(`--keep-raw` 원본으로 `--retile 원본 --hue 색 --out 경로` 재타일링 가능).
- 업로드는 `upload_asset` 또는 `upload_app.asset_uploads`(`format: svg`, `license: MIT`). 교체 시 자산 판 +1 및 `icon`/`assets` 동시 갱신. 단색 선 SVG(`currentColor`)는 앱 아이콘으로 쓰지 않는다.

## 2. 앱 배지 (블록 세트 39)

최상위 선택 필드 `badge`: 0 이상 정수 또는 `{"expr": "..."}`. `requires.blocks >= 39`(`APP_BADGE_VERSION_LOW`, v0.6.58+). 0 이하/비정수는 숨김, 100 이상은 `99+`. 배지가 하나라도 있으면 「앱 열기」 단추에 빨간 점 표시.

- 식은 `$apps`만 참조 가능(`store` 권한 없으면 0; `$state`/`$data`/`$data_meta`/`$storage`/`$client`/`$item`/`$event` 참조 시 `APP_BADGE_VARIABLE_FORBIDDEN`).
- 앱 목록/판 또는 스토어 새 판 표 변경 시만 재계산(창 상태/원천 기반 숫자는 미지원).
- 예: `{"expr": "$count($apps[origin != null and $not(modified) and latest.compatible = true and latest.release > origin.release])"}`.
- 시험: `preview_app`에 `apps` 표본(`latest` 포함)을 넘겨 `badge`와 `warnings` 확인.

## 3. 앱스토어 읽기와 설치 (store 2판부터 4판)

정적 스토어 목록 조회 및 설치/삭제 앱(기본 앱스토어 등) 전용 선언이다(정적 스토어 형식 정본: `eiaserinnys/kaleidoscope-appstore` README).

- **선언**: `requires.modules.store: 2`(1판은 `latest` 없음), `permissions: [{"module":"store","id":"catalog","label":"앱 설치"}]`. 앱 열기/바로가기 추가 시 `requires.modules.shell: 1` 추가.
- **원천**:
  - 단일 목록/상세: `{"kind":"store","store":"index","permission":"catalog","server":바인딩}`(상세는 `"store":"app"` + `id`, `server` null이면 휴면, `refresh_secs` 생략 시 수동 재조회).
  - 다중 목록(`store` 3판): `{"kind":"store","store":"indexes","permission":"catalog","servers":{"state":"servers"}}`(주소 배열 정규화/중복 제거, `refresh_secs` 불가). 응답 `stores[]`는 `server`, `state`(`ready`/`permission_required`/`error`), `error`(`id`/`message`/`details`), `items`, 성공 시 `generated_at`. `permission_required` 행은 `store.allow_server` 호출.
  - 목록 `items`와 상세에는 정적 형식 1판 필드에 `server`, `compatible`(false면 설치 불가)이 추가되며 `icon`/`screenshots`는 미디어 참조 그대로 전달.
- **동작**:
  - 설치: `{"store.install":{"permission":"catalog","server":{"expr":"$data.detail.server"},"id":{"state":"selected"},"release":{"state":"release"}}}` (`release`는 양의 정수 필수, null 오류).
  - 삭제: `{"store.remove":{"permission":"catalog","id":{"state":"selected"}}}` (확인은 `button.confirm`).
  - 바꾸기와 커스텀 삭제(`requires.modules.store: 4`): 설치에 `"replace": true`(권한 같아도 늘 동의 창 표시, 창/저장값 유지, 출처 전환), 삭제에 `"allow_custom": true`(기본 앱 id 거부, 원격 연결 기기는 서버 기록에서 삭제).
  - 서버 허용(`store` 3판): `{"store.allow_server":{"permission":"catalog","server":{"state":"server"}}}` (공개 HTTPS 밖 주소 접근 동의 후 원천 재조회, HTTP 비암호화 경고).
  - 앱 열기/바로가기(`shell` 1판): `{"shell.open":{"app_id":...}}`, `{"shell.add_shortcut":{"app_id":...}}` (확인: `$shell.desktop_shortcut_app_ids`).
  - JSON 파일 가져오기(`requires.modules.shell: 2`): `{"shell.import_app":{}}` (창 자동 열기 없음, 취소 시 후속 중단).
- **쉘 검증**: manifest 해시 대조 후 권한 동의 창 표시(`kaleidoscope-app-data` 1절). 동일 출처 동일 권한 업데이트는 재동의 생략, 수정본 덮어쓰기 차단(`STORECLIENT_INSTALL_LOCAL_MODIFIED`; 에러코드 `STORECLIENT`/`REGISTRYINSTALL`).
- **`$apps`**: `id`, `name`, `version`, `origin`, `latest`, `installed_version`, `modified`, `builtin`, `icon`.
  - 설치 여부 `$exists($apps[id = $item.id])`, 커스텀 앱 `$apps[builtin = false and origin = null]`.
  - `icon`은 `{"app_icon": 앱 id, "app_version": 판}` 또는 null(`list`/`image` 블록에 그대로 전달 시 `requires.blocks >= 63`, v0.6.107+).
- **`latest`(`store` 2판)**: `{release, compatible}` 또는 null(코어 기동 10초 후 및 1시간마다, `store: index`/`indexes` 조회 시 갱신). 업데이트 가능 식: `$apps[origin != null and $not(modified) and latest.compatible = true and latest.release > origin.release]`.
- **시험**: `preview_app`에 `data`(목록/상세/`stores` 표본, 예: `state: "ready"`와 `state: "permission_required"`, `STORECLIENT_SERVER_PERMISSION_REQUIRED`)와 `apps` 표본 전달. 실제 설치/동의 창은 시험 스토어+로컬 시험 쉘에서 확인.

