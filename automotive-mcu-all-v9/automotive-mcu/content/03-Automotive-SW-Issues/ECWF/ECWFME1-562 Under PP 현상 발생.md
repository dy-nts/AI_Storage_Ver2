---
id: NOTE-SWISSUE-001
title: "ECWFME1-562 Under PP 현상 발생"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECWF ME1 와이퍼 제어기 SW, SOP 단계]
issue_status: resolved
reproduced: false
source_ids: [ECWF-001]
last_verified: 2026-11-30
aliases: [ECWFME1-562, Under PP]
tags: [sw-issue, ecwf, wiper, return-pp, under-pp, overrun, gain-tuning]
related: []
---
# ECWFME1-562 Under PP 현상 발생
## 한눈에 보기
- Return PP(PP 복귀) 중 PP 부근에서 오버런이 생기고, 그 뒤 상태가 `WIPE_STOP_OUT`으로 넘어가 모터가 OUT 방향으로 구동되면서 Under PP 현상이 발생합니다.
- 보고서는 Return PP 제어 게인(Position P, Speed I)을 올리고 감속 구간을 줄인 설정에서 발생하고, 게인을 낮추고 감속 구간을 늘린 설정에서는 발생하지 않았다고 비교합니다.
- 조치는 SW 튜닝이며 보고서에 "튜닝 완료"로 기재됩니다. 튜닝 후 검증 수치는 보고서에 없습니다.
## 증상
- 시점·위치: Return PP 시, PP 부근.
- 현상: Under PP가 발생합니다. 보고서에 Under PP의 정의는 없습니다. 이어지는 동작 설명으로 보아 PP 복귀 중 오버런 뒤 반대(OUT) 방향으로 구동되는 현상으로 읽힙니다(해석).
- 발생 과정(보고서 2쪽):
  1. `STOP_PP` 상태로 천이한 뒤 `POSMR_O_Speed > 1.0` 조건이 만족되어 `DWS_ITN_SNOW_PP_Flag` 변수가 해제(CLR)됩니다.
  2. 오버런이 발생해 `POSMR_O_Angle > 197.5` 조건이 만족되고 `WIPE_STOP_OUT`으로 상태가 천이합니다.
  3. `WIPE_STOP_OUT` 상태에서 Duty 300(단위는 보고서에 없음)을 출력해 모터가 OUT 방향으로 동작하고 Under PP가 발생합니다.
- 트레이스 캡처 3장(단계별)이 첨부되어 있습니다. 두 번째 캡처에서 OCR로 `POSMR_O_Angle` 약 197.58이 읽혀 임계값 197.5 초과와 부합합니다. 캡처 값은 OCR이라 참고용입니다.
## 원인
- 보고서의 원인 분석(3쪽): 파라미터를 비교하면 아래와 같습니다.

| 파라미터 | Under PP 미발생 | Under PP 발생 |
|---|---|---|
| Return_PP_position_KP | 200 | 400 |
| Return_PP_speed_KI | 90 | 100 |
| Return_PP_DECRATIO | 40 | 15 |

- 해석(보고서 기재): Position P 게인이 커지면 목표에 가까워져 오차가 줄어도 높은 출력을 내려 하고, Speed I 게인이 커지면 누적 오차 때문에 높은 출력을 내려 하며, 감속 구간이 줄어 감속할 시간이 부족해 오버런이 생긴다고 설명합니다.
- 이 설명은 보고서의 추정 서술이며, 개별 파라미터의 기여도를 분리한 실험은 보고서에 없습니다. 세 값이 동시에 다른 두 설정을 비교한 것이기 때문입니다(해석).
## 해결·우회
- 개선 계획(3쪽): (1) Under PP가 생기지 않으면서 동특성도 만족하는 튜닝, (2) Under PP 방지용 신규 로직 설계.
- 4쪽 AS-IS/TO-BE: AS-IS는 "Under PP 방지를 위한 SW 튜닝 미흡", TO-BE는 "튜닝 완료"로 표기됩니다. 비교용 코드 캡처 2장이 있고, OCR로 읽은 범위는 다음과 같습니다.
  - `ReturnPP_speedKP`: AS-IS 200u → TO-BE 100u
  - `ReturnPP_positionKI` 20u, `ReturnPP_positionKD` 1u, `ReturnPP_speedKD` 5u는 두 캡처에서 같습니다.
  - `ReturnPP_positionKP`와 `ReturnPP_speedKI`는 OCR로 판독하지 못했습니다.
- 3쪽 표의 이름(`Return_PP_position_KP` 등)과 4쪽 코드의 매크로 이름(`ReturnPP_positionKP` 등)이 달라 두 값 묶음의 대응은 확인하지 못했습니다.
- 신규 방지 로직을 실제로 넣었는지는 보고서에 없습니다.
## 재현·검증
- 재현 절차·환경(차량, 노면, 온도, SW 버전)은 보고서에 없어 `reproduced: false`로 둡니다.
- 파라미터 비교에서 "미발생" 설정이 있다는 점이 유일한 검증 정보입니다. 튜닝 후 반복 시험 횟수와 동특성 결과는 기재되지 않았습니다.
- 같은 제목의 작성자 표기 없는 사본은 원인·개선 쪽이 "작성 필요"인 초안이어서 이 완성본을 기준으로 했습니다.
## 근거
- Source ID: ECWF-001
- 위치: 슬라이드 1(현상), 2(SW Design, 상태 천이), 3(원인·개선 계획), 4(AS-IS/TO-BE)
- 요약인지 해석인지: 요약. "해석"으로 표시한 부분은 이 노트의 해석입니다.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]]
