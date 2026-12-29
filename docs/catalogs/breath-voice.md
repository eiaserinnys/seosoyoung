---
axis:
- subject.breath-voice
applies_to:
  media:
  - video
  operations:
  - plan
  - generate
sample_cues:
- Sharp Inhale
- Voice Crack
- Decision Pause
- Through the Teeth
title: breath-voice
description: '대사가 있는 인물 연기 영상에서 숨, 멈춤, 목소리의 결(13종)을 정하는 어휘 카탈로그. 원어 대사를 동시 녹음하는 영상
  생성(Seedance 2.5 등)에 쓴다.

  '
tags:
- catalog-entry
- breath-voice
- catalog-body
source_path: catalogs/breath-voice
id: pub_88ae7202145a
category: catalog
subcategory: common
updated_at: '2026-11-23T09:46:00.400Z'
---

# breath-voice (영상 연기용 호흡과 목소리 13종 카탈로그)

대사가 있는 인물 연기 영상에서 비트마다 숨, 멈춤, 목소리의 결을 지정할 때 쓰는 범용 어휘 카탈로그다. Seedance 2.5처럼 원어 대사를 동시 녹음하는 영상 모델에서 쓴다. 시선과 몸짓은 `body-acting`, 표정은 `character-acting`이 맡는다. 출처는 Foyege의 Seedance 2.5 연기 단편 해설(2026)과 일반 연기 연출 어휘다.

## 0. 쓰는 법

1. 항목을 골라 `cues`를 비트의 자연어 문장 재료로 쓴다. 항목 ID는 프롬프트에 넣지 않는다.
2. 어느 문장 사이, 어느 단어에서 일어나는지 붙인다. 문장 사이의 멈춤은 빈자리가 아니라 결단하는 동작으로 쓴다.
3. 한 비트에는 한두 개면 충분하다. 실제 호흡, 침 삼킴, 공간 반사음을 남기라는 조건은 전역 제어에 한 번만 둔다.

## 1. 호흡과 목소리 13선 (`axis: subject.breath-voice`)

| 항목 ID | 영문 캡션 | 한국어 의미 | 연기에서 읽히는 것 | 프롬프트 표기 (`cues`) |
|---|---|---|---|---|
| `#sharp-inhale` | `Sharp Inhale` | 짧고 급한 들숨 | 결단, 충격 직후 | `one short, sharp inhale between sentences` |
| `#shaky-breath` | `Shaky Breath` | 떨리는 숨 | 울음 직전 | `breath trembles audibly on the exhale` |
| `#held-breath` | `Held Breath` | 숨 참기 | 긴장, 말을 삼킴 | `holds the breath for a moment, chest still` |
| `#long-exhale` | `Long Exhale` | 긴 날숨 | 체념, 안도 | `a long, slow exhale through the nose` |
| `#broken-inhale` | `Broken Inhale` | 부서지는 들숨 | 울음이 새어 나옴 | `a short, broken, catching inhale before the last word` |
| `#voice-crack` | `Voice Crack` | 목소리 갈라짐 | 감정의 첫 파열 | `voice cracks for the first time on the stressed word` |
| `#volume-drop` | `Volume Drop` | 음량과 속도 하강 | 공격성 소멸, 체념 | `the next sentence comes noticeably quieter and slower` |
| `#volume-spike` | `Volume Spike` | 짧은 음량 상승 | 억눌린 분노의 짧은 폭발 | `volume spikes briefly on the trigger words, then drops back` |
| `#through-teeth` | `Through the Teeth` | 이 사이로 짜내기 | 억누른 분노 | `words squeezed out fast and sharp through clenched teeth` |
| `#blocked-speech` | `Blocked Speech` | 말이 막힘 | 감정에 목이 메임 | `opens the mouth to speak but no sound comes at first` |
| `#decision-pause` | `Decision Pause` | 결단의 멈춤 | 본심을 말할지 정함 | `a pause under half a second before the next line, as if deciding whether to say it` |
| `#final-hold` | `Final Hold` | 마지막 정지 | 이미 답을 아는 질문 | `voice lowers on the last word, then holds still for 0.3 seconds` |
| `#cut-in` | `Cut-in` | 말 끊고 들어가기 | 격앙, 다툼 | `cuts in before the other person finishes the line` |

