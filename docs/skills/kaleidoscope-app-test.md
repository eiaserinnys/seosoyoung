---
title: kaleidoscope-app-test
description: 'kaleidoscope 앱 정의의 식을 preview_app으로 확인하고 로컬 시험 쉘로 화면을 찍어 본다. kaleidoscope-app
  7단계, upload_app으로 올리기 전에 부른다. 쉘 자체 개발의 시험은 대상이 아니다.

  '
tags:
- skill
- common-skill
- kaleidoscope-app-test
- skill-body
source_path: skills/kaleidoscope-app-test
id: pub_074bbace39c1
category: skill
subcategory: common
updated_at: '2026-12-01T17:47:51.878Z'
---

# kaleidoscope-app-test

`kaleidoscope-app` 7단계 시험 절차다. 앱 정의를 올리기 전에 식과 화면을 검증한다. 시험 스크립트는 `$AGENT_COMMON_FILES_DIR/skills/kaleidoscope-app/scripts/sandbox.py`다.

## 식 확인: `preview_app`

`preview_app(definition, state, data)`는 운영 서버에서 정의를 검사하고 식 계산값을 반환한다(미저장). `relay` 원천은 서버가 실제 조회하고, 기기 원천(`folder`, `file`, `oauth`)은 `data`에 원천별 표본을 넘긴다.

- 기본 앱 id 미리 보기는 거부되므로 리포 정의와 로컬 시험 쉘로 확인한다.
- 결과의 pointer/상태/값과 `notes`(미등록 연결 경고)를 확인한다. 배열 자리에 객체 하나가 오면 JSONata 단건 벗기기다.

## 화면 확인: 로컬 시험 쉘

Linux의 devbridge HTTP 운반 기반 로컬 서버(임시 DB)+실제 코어+개발용 쉘로 앱을 올려 촬영한다(운영 서버/디렉터 PC 미접촉). Tauri IPC/WebView2/Windows 쉘 경로는 지나지 않으므로 이진 저장/파일 등 신규 쉘 경로에 의존하면 Windows E2E 커버리지를 확인하고 부족 시 추가 후 「운영 쉘에서 확인」을 남긴다.

```bash
H="$AGENT_COMMON_FILES_DIR/skills/heavy-work-verify/scripts/heavy_verify.py"
S="$AGENT_COMMON_FILES_DIR/skills/kaleidoscope-app/scripts/sandbox.py"
python3 "$H" --timeout 580 -- python3 "$S" prepare            # origin/main
python3 "$H" --timeout 580 -- python3 "$S" prepare --pr 221   # PR HEAD
python3 "$H" --timeout 400 -- python3 "$S" run --pr 221 --app 앱.json --folder 표본폴더 --state '{"file": "a.md"}' --out 산출폴더
```

- 스크립트 옵션이 이 문서와 다르면 임시 사본을 만들지 말고 `git -C "$AGENT_COMMON_FILES_DIR" pull --ff-only`로 갱신한다.
- 커밋별 캐시는 공용 `$HOME/.cache/kaleidoscope-sandbox/<sha>`(최근 6판 유지, 실행 중 판 보호)를 쓴다. `KALEIDOSCOPE_SANDBOX_CACHE`로 분리하지 않는다(중복 Rust 빌드 방지).
- `prepare`: 기본 `origin/main`, `--pr <번호>`, `--ref <브랜치|sha>`. UI만 변경 시 기존 Rust 바이너리 재사용(수십 초), Rust 변경 시 2~3분(느린 디스크 노드에서 `--timeout 580` 초과 시 재실행하면 캐시 이어짐).
- `run`: `--pr`/`--ref` 또는 `--version <sha>` 지정(미지정 시 `origin/main`, 실제 커밋은 `result.json` `shell_commit`으로 확인). 서버/코어 최대 180초, 데스크톱/앱 창 각 최대 240초 대기(고정 sleep 우회 금지).
- 산출물: `<앱 id>.png`, `screen.png`, `logs/`(마지막 256KiB), `result.json`(업로드/검사 오류, 창 상태, 작업 조회, 콘솔 오류, `ui_source.root`/`css`, `ui_address`). 임시 폴더(`/tmp/kaleidoscope-sandbox-*`)는 자동 정리되므로 수동 삭제 금지(시나리오 내부에서만 `sb.tmp` 참조, 종료 후 `sb.logs` 확인).
- 주요 옵션: `--folder`(표본 폴더), `--state`(초기 상태 덮어쓰기), `--viewport`(기본 `1440x900`), `--no-auto-grant`(폴더 자동 허용 생략), `--pc-roots 파일.json`, `--connection 이름=https://주소`(무인증 공개 API 또는 로컬 읽기 중계), `--scenario 파일.py`(전역 `page`, `sb`: `sb.window(id)`, `sb.shot(이름, id)`, `sb.snapshot()`, `sb.core(명령)`, `sb.set_state(창 id, 상태)`, `__file__`).
- 주의: 쉘은 SSE/원천 네트워크를 유지하므로 `wait_for_load_state("networkidle")` 사용 금지(요소 가시성 대기). 썸네일 로딩 완료 후 조작 시작, `page.on` 콜백 내부 `response.text()` 호출 금지(수집 후 외부 읽기). `web_view`는 개발용 쉘 미지원. 화면 서버는 루프백 `127.0.0.N:1420`으로 격리 실행.
- 촬영본을 직접 열어 공통 카탈로그 `kaleidoscope-app-design`(1~8절) 기준으로 판정한다.

## 상태별 화면 (앱 디자인 지침 9절)

새 앱과 배치 변경 판은 아래 상태를 모두 찍어 판정하고 세라피엘 검수에 산출과 실행 방법을 넘긴다(표본 서버만으로 판정 금지).

| 상태 | 만드는 법 |
|---|---|
| 실제 자료 | 운영 서비스 읽기 전용 로컬 중계(GET만 통과, 그 외 403 차단)를 띄워 `run --connection 이름=http://127.0.0.1:포트` 연결 |
| 빈 상태 | 중계가 목록 빈 배열 반환 |
| 불러오는 중 | 중계 응답을 몇 초 지연시켜 그 사이 촬영 |
| 오류 | 중계가 해당 원천 경로만 500 반환 |
| 로그인 필요 | 로컬 relay로 재현 불가; 오류 상태와 같은 자리로 위치를 확인하고 로그인 단추 동작은 미확인으로 기재 |
| 최소 창과 넓은 창 | 시나리오에서 `sb.core({"op": "window.set_rect", "window_id": sb.window_of(앱 id)["id"], "rect": {"x": 40, "y": 60, "width": 폭, "height": 높이}})` (최소 360, 넓은 창 1000+; 필요 시 `sb.page.set_viewport_size` 확대) |
| 칸 키우기 | 분할선(`role=separator`)을 끌어 아래/오른쪽 칸 확장 후 빈 띠 여부 확인 |
| 열리는 것 | 대화상자, 고르기(다건/0건), 확인 창을 연 상태 |

상태별 파일 1장씩 저장하고, 판정은 지침 절마다 「맞다」/「어긋난다, 어디가」로 적는다(지침 10절 쉘 결함은 결함 번호 병기).

