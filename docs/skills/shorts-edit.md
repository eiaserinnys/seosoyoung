---
title: shorts-edit
description: '서소영 숏츠의 생성 클립을 1분 완성본으로 엮는다. 말 토막 잇기와 1.08배 마감, 되풀이 구절과 긴 쉼 고치기, 자막과
  위 문구, 손글씨 낙서, 모션 그래픽, 음악을 다룬다. 숏츠 클립이 다 모여 완성본을 엮거나 리테이크로 다시 엮을 때 사용한다. 기획부터 게이트까지는
  seosoyoung-shorts, 공개는 shorts-publish다.

  '
tags:
- skill
- common-skill
- shorts-edit
- skill-body
source_path: skills/shorts-edit
id: pub_f210102b9bc2
category: skill
subcategory: common
updated_at: '2026-12-14T02:04:11.918Z'
---

# shorts-edit

`seosoyoung-shorts`의 5단계다. 생성 클립에서 발화 토막만 이어 1분 안의 완성본으로 엮고, 자막, 위 문구, 손글씨 낙서, 모션 그래픽, 끼워 넣는 자료, 음악을 얹는다.

숏츠 스튜디오 발주 편은 글자와 그래픽의 정본이 스튜디오 컴포지션 스펙이고 조립은 `compose_spec.py`가 한다. 아래 「스튜디오 편: 스펙 우선과 소유 경계」를 먼저 따르고, 1~6절은 그 경계 안에서 쓴다.

## 스튜디오 편: 스펙 우선과 소유 경계

- 정본: 화면 글자(제목, 자막, 단계, 출처, 낙서, 카드)와 그래픽(끼움 자료, 알파 영상), 줄과 컷의 시간은 스튜디오 컴포지션 스펙과 서버가 셈한 `timeline`이 정한다. 고칠 일이 있으면 스펙을 고쳐(`shorts-studio-produce` 「컴포지션 읽기와 저장」) 다시 조립한다. tempest에서 자막과 그래픽을 직접 고치지 않는다(다시 조립하면 덮인다).
- `compose_spec.py`가 소유하는 것: 화면 컷 `cut:<cut_id>`, 줄 음성 `vo:<line_id>`(MAGI-2 컷), 컷 소리 `ca:<cut_id>`(Seedance 컷), 그래픽 `mg:<layer_id>`, 자막 전체(`text_import_ass`, 통째로 바꿈).
- 다시 조립: 자막은 통째로 바뀌고 그래픽은 스펙대로 다시 놓인다. 화면 컷과 소리는 없으면 더하고 테이크가 바뀌면 매체만 바꾸며, tempest에서 손댄 쉼 절단(`cut.slip`, 길이), 배속, 소리 페이드는 그대로 둔다. 시간표와 위치가 달라진 기존 요소는 `summary.json`의 `warnings`로 알려 주므로 tempest에서 맞춘다.
- 에이전트 몫: 음악(5절), 1절의 쉼 절단과 배속 손질, 2절 고치기, 6절 확인. 새로 더하는 요소는 위 접두어가 아닌 id(예: `bgm`)로 만들어 다시 조립에 보존되게 한다.
- 말 속도: 컷마다 `speed`를 따로 올리지 않고 스펙 `tempo`로 맞춘다. `compose_spec.py`가 컷 `speed`와 음성 `atempo`를 `tempo`로 둔다.
- 글꼴과 크기: 스펙의 `text_slots`(기본 NanumSquareRound, Pretendard)가 정본이다. `compose_spec.py files`가 쓰는 글꼴 파일을 찾아 올릴 목록에 넣는다. 3절의 몽돌 규격은 카드에서 직접 만드는 편의 기준이며 디렉터 지시 없이 스펙 값을 바꾸지 않는다.

## 0. 틀, 자산 경로, tempest

파이썬은 자산 생성(TTS, 낙서 PNG, 알파 모션 그래픽 mov, 자막 ASS 작성, 사진 손질)만 맡는다. 조립, 자막 입히기, 음량 믹스, 그레인, 렌더는 tempest가 맡는다.

틀 폴더(`seosoyoung-shorts` 0절, 기준 `c1954-loop-transformer-shorts/`)의 조각 표와 자산 스크립트를 작업 폴더로 복사해 표만 바꿔 쓴다. 틀 폴더의 `make_final_*.py`는 쓰지 않는다.

카드에서 직접 만드는 편은 편 조립 스크립트 `compose_c<번호>.py`를 두고 `seosoyoung-shorts`의 `batch.json`에서 `compose.command`와 `compose.output`을 지정한다. `shorts_batch.py compose "$D/batch.json"`은 조립 스크립트를 heavy-work runner로 실행한 뒤 길이, LUFS와 1초 접촉판을 만든다. 선택한 받아쓰기 명령도 heavy-work runner로 실행한다. 각 단계의 종료 코드와 원출력은 `logs/`에서 확인한다.

| 파일 | 역할 |
|---|---|
| `timeline.py` | 조각 표 `SEGS`(클립, 시작/끝), 배속, 조각별 프레임 수, 클립 시각 -> 완성본 프레임 변환(조립, 손글씨, 모션 그래픽 공용) |
| `compose_c<번호>.py` | 편 조립(자산 올리기, 컷과 소리 op, 자막 넣기, 렌더 내려받기) |
| `mg/doodle_c<번호>.py` | 까닥거리는 손글씨 낙서 알파 mov 생성(`--preview`로 실제 화면 배치 확인) |
| `mg/mg_*.py` | 설명 대목 알파 모션 그래픽 mov(예: `c1951-riemann-shorts/mg/mg_anim.py`, `c1954-loop-transformer-shorts/mg/mg_loop.py`) |
| `mg/face_track.py` | YuNet 얼굴 추적(원형 얼굴 창 좌표) |
| `mg/fix_line.py` | 생성 영상의 가로 선 프레임별 제거 |

MAGI-2와 복제 목소리 편은 조각 표에 클론 소리 판, MAGI 원본, 업스케일본을 병기한다(표의 예: `c1990-gemini-partial-credit-shorts/make_final.py`의 `SEGS`, `CUTS`). 컷에는 화면 원본을, 소리 클립에는 클론 소리를 넣는다.

공통 자산(`$SCRATCH_WORKSPACE_DIR` 기준):
- 글꼴: `.local/artifacts/c2046-mongdol-shorts/fonts/`(`Mongdol-Black.ttf`, `Mongdol-ExtraBold.ttf`, `Gaegu-Bold.ttf`). 손글씨 낙서만 `Gaegu-Bold`를 쓰고, 위 제목과 단계 문구, 대사 자막, 출처 줄은 모두 몽돌(SIL OFL 1.1)을 쓴다.
- YuNet 모델: `.local/tmp/c1951/yunet/yunet.onnx`
- 음악 후보: `.local/tmp/c1858/music/`, `.local/tmp/c1951/music/`

틀에 없는 모션 그래픽, 단어 단위 자막 시각, 박자 맞추기, 효과음이 필요하면 아래 카탈로그에서 도구를 고른다. 새 도구도 투명 영상 덮개나 시각 표로 출력해 조각 표 프레임에 맞추고 틀 전체를 바꾸지 않는다.

```link
pick: catalog
axis: [video.tooling]
optional: true
note: 틀에 없는 모션 그래픽, 자막 시각, 박자 맞추기, 효과음이 필요할 때만
```

### tempest 조립

연결은 `tempest.py`를 쓴다. 토큰은 `--env-file`의 `TEMPEST_BEARER_TOKEN`으로 넘긴다.

```bash
export TEMPEST_URL=<EDITOR_URL>
T=(python3 -P "$AGENT_COMMON_FILES_DIR/skills/seosoyoung-shorts/scripts/tempest.py" --env-file <ENV_FILE>)
"${T[@]}" tools batch_apply                       # 도구 입력 스키마
"${T[@]}" call project_create @project.json       # {category_id, kind, title}
"${T[@]}" upload --project <project_id> <파일...> --state uploads.json
"${T[@]}" call batch_apply @batch.json            # {project_id, base_version, batch_id, ops}
"${T[@]}" render <project_id> --out-dir out/render --outputs final,final720
```

- 프로젝트는 첫 판에만 만든다. 카테고리 「서소영의 작업실」 `<CATEGORY_ID>`, 종류는 「숏츠 25」 `<KIND_ID>`(기본), 「숏츠 24」 `<KIND_ID>`, 「가로 30」 `<KIND_ID>`다(`project_kind_list`로 확인).
- 영상, mov, 음악, 대사, 글꼴을 모두 올리고 `media_list`에서 `ready`를 확인한 뒤 컷에 쓴다. 같은 경로는 다시 올리지 않으므로 고친 자산은 새 파일 이름으로 만든다.
- `base_version`은 `doc_get`의 `version`, `batch_id`는 묶음마다 새 값이다. 판을 고칠 때는 같은 프로젝트에 바뀐 op만 보낸다.

| 일 | op와 인자 |
|---|---|
| 길이, 트랙 | `project.set_sequence {length}`, 겹치는 화면은 `track.add_video` 뒤 2번 이상 트랙 |
| 화면 | `cut.add {id, media, src_in_t, src_out_t, seq_in, track, speed, audio: null, layout, motion}` |
| 소리 | `audio.set_track {track, kind}`(`voice`, `music`), `audio.add_clip {id, track, media, seq_in, seq_out, src_in_t, atempo, fade_in, fade_out, target_lufs}` |
| 마무리 | `audio.set_target {lufs, tp}`, `project.set_grain {grain: 3}`, `output.upsert {name, lang: "KO", w, h, preset: "final"}` 두 개(`final` 1080x1920, `final720` 720x1280) |
| 고치기(대상은 `target_id`) | `cut.set_layout {layout}`, `cut.set_motion {scale, pos}`, `cut.replace_media {media}`, `cut.slip {delta_t}` |

실제 인자의 예는 `$SCRATCH_WORKSPACE_DIR/.local/artifacts/c1954-loop-transformer-shorts/compose_example.py`(읽기용)를 본다.

## 1. 조각 잇기

- 발화 토막만 잇는다. 컷 머리와 꼬리, 컷 안의 문장 사이 쉼은 발화 앞뒤 0.12초(원본 시각)만 남겨 완성본 문장 간격을 0.22초 안팎으로 맞춘다. 쉼표 자리 쉼(0.2~0.4초)과 절정 수치 앞 뜸은 유지한다.
- 말없는 웃음 비트(끄덕이기, 끙끙대기, 멍한 얼굴, 미소)는 남기되 0.8초 안으로 줄인다.
- 절단한 쉼 동안 자세가 크게 바뀌면 자르지 말고 약 3배 가속(컷 `speed` 약 3.2)해 2~3프레임으로 넘긴다. 절단 자리마다 앞뒤 프레임을 한 판에 나란히 확인한다.
- 배속은 완성본 말 속도로 정한다. 먼저 1.08배(컷 `speed`와 대사 클립 `atempo`를 같은 값으로, 음높이 유지) 25fps로 이은 뒤 받아쓰기 단어 시각 기준 `음절 수 / 초`를 잰다. 초당 6.5음절 미만이면 두 값을 같은 배수로 올려 6.5~7.5음절/초에 맞춘다. 이웃한 컷 간 배율도 맞춘다.
- 끝은 마지막 대사 0.15초 뒤에서 멈춤과 음악 꼬리 없이 끊어 첫 프레임으로 루프되게 한다(`shorts-script` 5절 수미쌍관 연결). 끝 손글씨는 마지막 대사와 함께 띄운다.
- 조각별 프레임 수를 고정해 경계를 맞춘다. `seq_in`과 페이드 값은 편집 프레임(「숏츠 25」는 50fps라 출력 프레임의 2배), `src_in_t`와 `src_out_t`는 `{num, den}` 초다. 원본 끝에서 모자라는 프레임은 마지막 프레임 PNG 컷으로 채운다.
- 화면은 1번 트랙에 놓고 컷 소리는 `audio: null`로 둔다. `1080x1920` 확대와 인코딩은 렌더가, 그레인은 `project.set_grain 3`이 맡는다. 펀치인 확대는 머리 위 여백이 사라지므로 금지한다.
- 480p 원본은 그대로 두면(contain) 왼쪽에 1px 검은 줄이 생긴다. 컷 `layout`을 `{preset: "full", bg: {kind: "black"}, panels: [{rect: [0,0,1080,1921], crop: {cx: 0.5, cy: 0.5, h: 1}}]}`로 늘리거나 `cut.set_motion`의 `scale`을 1.001로 둔다.
- 복제 목소리를 MAGI 입에 맞춰 토막 낼 때는 쉼에서만 자르고 낱말 가운데를 자르지 않는다. 자리는 소리 클립의 `seq_in`과 `src_in_t`로 맞춘다.

## 2. 다시 찍지 않고 고치기

수정한 클립은 중간 파일(`out/<클립>_fix.mp4`, `_cut.mov`, `_ramp.mov`)로 저장해 조각 표에서 원본 대신 참조한다(조각 번호 유지). 조각 추가/분할 시 덮개, 자막, 손글씨, 모션 그래픽 표의 조각 번호도 함께 수정한다.

- 되풀이 구절/끼어든 말: 앞뒤 무음 구간에서 잘라 낸 중간 파일로 대체하고 받아쓰기로 재확인한다.
- 몸짓만 있는 긴 쉼: 발화 없는 구간만 2배속 처리한다.
- 짧은 잡음(혀 튕김 등 수십 ms): 짧은 교차 페이드로 제거하고 뒤쪽 무음 구간에 같은 길이 무음을 넣어 싱크를 맞춘다.
- 화면/발음 분리 합성: 두 판의 발화 시작/끝 시각 일치를 확인한 뒤 화면과 소리를 섞는다.
- 허공 가로 선: `fix_line.py`로 해당 시각부터 선을 추적 제거한다.

## 3. 글자 (ASS)

카드에서 직접 만드는 편의 규격이다. 스튜디오 편은 스펙의 `text_slots`와 글자 층이 정본이며 ASS는 스펙에서 서버가 만든다.

자막 시각은 프레임 칸에 맞추고 반 프레임 앞당겨 컷과 같은 프레임에 바뀌게 한다.

ASS 파일은 영상에 직접 입히지 않고 `text_import_ass {project_id, lang: "KO", ass, base_version}`로 넣는다(다시 넣을 때는 `replace: true`). ASS가 쓰는 글꼴 파일도 올린다. `.ttc`는 받지 않으므로 필요한 얼굴을 `.otf`로 꺼내 올린다.

| 자리 | 글꼴과 크기 | 위치 |
|---|---|---|
| 위 제목 두 줄 | 몽돌 Black (`Mongdol Black`) 110~124px(실제 ASS 렌더 기준 긴 줄 가로 폭 화면의 85~90%, 양쪽 여백 각 55~80px 목표), 검은 외곽선 10, 1px 굵힘, 그림자 2 | 위 정렬 MarginV 22~70 (머리나 모자 위 여백 맞춤) |
| 단계 문구 | 몽돌 Black (`Mongdol Black`) 48px, 반투명 상자 | 위 제목 아래 (여백 좁으면 아래 정렬 MarginV 640, 대사 자막 위) |
| 대사 자막 | 몽돌 Black (`Mongdol Black`) 74px (최소 72px, 임의 축소 금지) | 아래 정렬 MarginV 245~380 (하단 자료 카드 아래, 유튜브 UI 위) |
| 출처 줄 | 몽돌 ExtraBold (`Mongdol ExtraBold`) 34px, 반투명 상자 | 아래 정렬 MarginV 300 (대사 자막 바로 밑) |

- 위 제목은 2레이어 1px 굵힘(아래 레이어 외곽선 11 + 검은 테 + 그림자, 위 레이어 외곽선 1 + 글자색 동일 `\3c` + 그림자 0)을 쓴다. **반드시 실제 ASS 렌더 1프레임으로 픽셀 폭을 실측해** 긴 줄 기준 양쪽 가로 여백이 각 55~80px(화면 폭 1080px의 85~90%)이 되도록 크기를 맞춘다. 이전 편 스크립트의 작은 숫자(82~94px)를 그대로 복사하거나 머리나 모자 여백 때문에 100px 아래로 임의 축소하지 않으며, 위 공간이 좁으면 크기를 줄이는 대신 `MarginV`를 22~35로 올린다. 2px 굵힘은 받침 속이 메워지므로 금지하고, 한 줄 15자 초과 시 크기를 줄이지 말고 문구를 줄인다.
- 대사 자막은 `74px` 기준을 지킨다. 긴 문장이 1줄을 넘거나 좌우 여백이 좁으면 글자 크기를 58~66px로 줄이지 말고 1줄 16~20자 안팎의 자연스러운 호흡 단위로 2토막으로 나눈다.
- 출처 줄은 머리 가림 방지를 위해 항상 대사 자막 밑에 둔다.
- 자막의 영어 고유명은 영어, 숫자는 숫자로 표기한다. 대사에서 뺀 이름과 근거는 단계 문구로 보강한다.
- 글꼴은 게임 업계 사용 제한 라이선스 여부를 사전 확인한다(쿠키런 글꼴 금지). 몽돌(SIL OFL 1.1)은 상업과 영상 이용 모두 자유롭다.

## 4. 손글씨 낙서, 모션 그래픽, 끼워 넣는 자료

- 손글씨 낙서: 웃음 포인트에 `doodle_c<번호>.py`로 알파 mov(qtrle: 등장 4프레임 팝, 3프레임 흔들림, 지그재그 지우기, 화살표)를 만들어 위 트랙 컷으로 얹는다. 글꼴은 `Gaegu-Bold`를 쓰고(나눔손글씨 펜 금지, `×`/`✔` 미지원이므로 `x`와 획 체크 사용), 화면 가장자리 24px 안쪽으로 배치하며 `--preview`로 얼굴 가림을 확인한다.
- 모션 그래픽: 개념 설명 대목에 Python 알파 mov를 만들어 위 트랙에 얹는다(`media_list`에서 `has_alpha` 확인). 한쪽 벽 빈 공간에 띄우거나 전체 덮개 + `face_track.py` 원형 얼굴 창(창까지 Python 영상에 합성)을 남긴다. 그래프는 실제 계산값을 그대로 쓴다.
- 끼워 넣는 자료(예고편, 사진, 발표문, 그래프, 시연 화면): 이름, 수치, 주장이 나오는 줄마다 붙이되 서소영을 화면에서 빼지 않는다. 빈 벽에 자료 판을 띄우거나, 전체 폭 자료는 중앙 `1080x608` 배치 + 상하 흐림 채움 + `face_track.py` 원형 얼굴 창으로 구성한다. 4~10초 초반 핵심 구간에서는 서소영 풀스크린과 아래 반 화면 카드를 유지하며, 검정 배경 위에 정지 이미지와 반 크기 PIP로 얼굴과 배경을 잘라 내어 4초 이상 고정하지 않는다. 오른쪽 아래에 출처를 적고, 대상 이야기가 시작되는 컷 첫 프레임부터 천천히 확대하며 인용문은 형광펜으로 강조한다(`c1951-riemann-shorts/mg/make_insert.py`).
- 스튜디오 편은 만든 끼움 자료와 알파 mov를 스펙의 `media` 층(`insert`, `alpha`, 위치 `rect`, 천천히 확대 `zoom_to`)으로 넣고 tempest 위 트랙에 직접 얹지 않는다. 알파 mov는 브라우저 미리보기용 webm을 함께 만들어 `preview_path`에 둔다. 손글씨 낙서 글자는 `doodle` 글자 층으로 넣는다.
- 전체 폭 끼움은 위 트랙 컷의 `layout`을 `{preset: "wide", bg: {kind: "blur"}, panels: [{rect: [0,656,1080,608], crop: {cx: 0.5, cy: 0.5, h: 1}}]}`로 둔다. 흐림 배경은 `bg`의 `blur`(1920 기준 sigma, 기본 10), `brightness`(기본 -0.18), `saturation`(기본 0.72)으로 조절한다. 천천히 확대는 패널의 `crop_to`(컷 동안 `crop`에서 옮겨 감), 고정 확대는 `cut.set_motion`의 `scale`을 쓴다.
- 첫 2초 훅: 대본 첫 줄의 훅을 화면, 문구, 소리로 받칠 장치(결론 먼저, 숫자 크게, 빠른 카운트다운, 화면 끼어들기, 순간 무음 뒤 쾅 등)가 필요하면 아래 카탈로그에서 고른다. 화면 전체를 키우는 장치(순간 줌인, 질문 줌)는 1절의 펀치인 금지에 따라 덮개 글자나 자료 판에만 쓴다. 0.0초 첫 프레임의 핵심 실물 자료는 0.4~0.5초 슬라이드업으로 미루지 않고 0.0초부터 이미 100% 떠 있게 둔다.

```link
pick: catalog
axis: [edit.hook]
optional: true
note: 첫 2초를 받칠 편집 장치를 고를 때만
```

## 5. 음악과 음량

- 편마다 다른 저작권 안전 곡(Mixkit 무료 라이선스 등 상업 SNS 허용, 출처 표기 불필요)을 고른다.
- 후보 곡을 1~4kHz(대사 대역) 에너지 비율과 5초 RMS로 비교해 대사와 덜 겹치고 고른 곡을 고른다(`.local/tmp/c1951/scripts/music_metrics.py`).
- 컷 소리는 `audio: null`로 두고 대사와 음악을 오디오 클립으로 넣는다. 대사는 조각마다 `target_lufs -16`(0.4초 미만 조각은 `level_db`)에 `fade_in`, `fade_out` 1을 준다.
- 음악은 실제 사용 길이 클립에 `target_lufs -33`, 시작 0.8초 페이드인, 끝 0.4초 이내 페이드아웃을 준다. 최종 음량과 최대 피크는 `audio.set_target {lufs: -16, tp: -1}`로 맞춘다.

## 6. 완성본 확인

- 렌더 전 `doc_check` 경고를 본다. 렌더 뒤에는 교차 받아쓰기 결과, 1초 접촉판(`shorts_batch.py compose`가 만들고, 스튜디오 편은 `final.mp4`에서 `seosoyoung-shorts` 3절 명령으로 만든다), 덮개와 자료 경계 앞뒤 프레임, 전체 및 구간별 음량을 모델이 직접 확인한다.
- 0.0초 첫 프레임에서 대본이 정한 핵심 실물 자료가 슬라이드업 지연 없이 이미 100% 떠 있는지, 4~10초 초반에 검정 배경 정지 이미지와 반 크기 PIP가 4초 이상 고정되지 않았는지, 끝 부분에 종료 신호 뒤 무음 꼬리가 남지 않았는지 1초 접촉판과 0초 프레임으로 직접 확인한다.
- 문장 사이 쉼은 음악이 깔려 무음 검출이 불가하므로 조립 스크립트 시간축으로 잰다(`.local/tmp/c1990-photo-tools/outgaps.py`).
- 청취할 수 없으므로 받아쓰기와 측정으로만 확인했음을 보고의 미확인 항목에 명시한다.
- 판마다 `history_checkpoint {project_id, name: "c<번호> v<N>"}`로 판 이름을 남기고 내려받은 `out/final_v<N>.mp4`를 보존한다. 노트에 프로젝트 주소, 변경 사항, 길이, 프레임 수, 음량을 기록한다.
- 판을 고치며 원본 프레임이나 실측 음량에 맞춰야 하면 `cut.slip`과 클립별 `target_lufs` 값으로 조정한다.

