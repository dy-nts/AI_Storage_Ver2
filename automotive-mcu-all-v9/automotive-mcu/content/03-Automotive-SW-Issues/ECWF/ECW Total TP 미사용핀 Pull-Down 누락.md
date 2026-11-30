---
id: NOTE-SWISSUE-006
title: "ECW Total TP 미사용핀 Pull-Down 누락"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECW 제어기 Front TLE9877, Rear TLE9877, Rear TLE9853 (양산 MCU 미사용 핀 설정)]
issue_status: open
reproduced: false
source_ids: [ECWF-006]
last_verified: 2026-11-30
aliases: [TP 미사용핀 Pull-Down 누락, 미사용 핀 전수 조사]
tags: [sw-issue, ecwf, unused-pin, pull-down, gpio, tle9877, tle9853, xtal1, port-config]
related: []
---
# ECW Total TP 미사용핀 Pull-Down 누락
## 한눈에 보기
- 양산 MCU의 미사용 핀 설정을 전수 조사해 보니, 미사용 핀에 Pull-Down 또는 GND 처리가 빠진 곳이 MCU 3종(Front TLE9877, Rear TLE9877, Rear TLE9853)에서 모두 확인됐습니다.
- 개선 필요 항목은 Front TLE9877 4건, Rear TLE9877 6건, Rear TLE9853 1건으로 모두 11건입니다.
- 보고서는 Front TLE9877의 SW 개선(포트 레지스터 값과 핀 설정 화면)만 AS-IS/TO-BE로 보여 줍니다. Rear 쪽 개선과 검증 결과는 보고서에 없습니다.
## 증상
- 현상(보고서 1쪽): "TP(미사용핀) Pull-Down 처리 누락". 보고서는 TP를 풀어 쓰지 않았습니다. 제목과 내용으로 보아 미사용 핀 쪽 시험점으로 읽힙니다(해석).
- 조사 범위: 양산 MCU 미사용 PIN 설정 전수 조사.
- 개선 필요 항목(보고서 1쪽 표):

| MCU | 개선 필요 항목 |
|---|---|
| Front TLE9877 | SH3 GND 누락 / P02 Pull-Down 누락 + 양산 시 Input 설정 누락 / P13 Pull-Down 누락 / XTAL1 GND 누락 |
| Rear TLE9877 | SH3 GND 누락 / P01 Pull-Down 누락 + 양산 시 Input 설정 누락 / P03 Pull-Down 누락 + 양산 시 Input 설정 누락 / P02 Pull-Down 누락 / P13 Pull-Down 누락 / XTAL1 GND 누락 |
| Rear TLE9853 | XTAL1 (P2.0) GND 누락 |

- 항목 유형은 두 가지입니다(해석).
  - GND 누락: SH3, XTAL1. 핀을 GND에 묶는 처리가 빠진 것이므로 하드웨어 쪽 처리로 읽힙니다.
  - Pull-Down 누락: P01, P02, P03, P13. 이 중 P02(Front), P01·P03(Rear)는 "양산 시 Input 설정 누락"이 함께 적혀 있어, 양산 SW에서 핀 방향이 입력으로 설정되지 않았다는 뜻으로 읽힙니다.
- 측정(보고서 2쪽): "GPIO Pull Mode에 따른 TP 전압 측정 (Front TLE9877 P13 Input)". Pull None과 Pull Down 상태의 오실로스코프 캡처 2장이 있습니다. 캡처 이미지는 OCR로 읽었으나 전압 값은 판독하지 못해 이 노트에 옮기지 않았습니다.
## 원인
- 보고서에 명시된 원인 문장은 없습니다. 전수 조사 결과 표가 곧 원인 분석이며, 미사용 핀이 Pull-Down 또는 GND로 처리되지 않았다는 것이 근거 사실입니다.
- 해석(일반 지식): 입력으로 설정된 핀에 Pull 처리가 없고 외부에서도 고정되지 않으면 핀 전압이 불안정해질 수 있습니다. 보고서의 2쪽 측정은 Pull None과 Pull Down에서 TP 전압을 비교해 이를 확인하려는 것으로 보입니다. 보고서가 이 인과를 직접 서술하지는 않습니다.
- 이 누락이 실제로 어떤 불편(소비 전류, 노이즈, 오동작)을 일으켰는지는 보고서에 없습니다.
## 해결·우회
- Front TLE9877 S/W Improvement(보고서 3쪽, 위치 기준으로 왼쪽을 AS-IS, 오른쪽을 TO-BE로 읽음):
  - 핀 설정 도구 화면 2장(Port 0~2의 Pin 목록, 탭: BSL, SCU, PMU, MON, Interrupt, IO, ADC1, ADC2, BDRY, BEMF, CCU6, GPT12E, Timer)이 AS-IS/TO-BE로 나란히 있습니다. 두 화면의 차이는 판독하지 못했습니다.
  - IO 레지스터 정의 코드 2장(`REG_PORT_P0_DIR`, `REG_PORT_Px_PUDEN`, `REG_PORT_Px_PUDSEL` 등)이 AS-IS/TO-BE로 있습니다. OCR로 읽은 범위는 다음과 같습니다(신뢰도 낮음).
    - `REG_PORT_P1_PUDEN`: AS-IS 0x10u, TO-BE는 값을 읽지 못함(표시가 가려지거나 강조된 것으로 보임).
    - `REG_PORT_P0_PUDEN`, `REG_PORT_P2_PUDEN`: AS-IS 0x00u, TO-BE는 값을 읽지 못함.
    - `REG_PORT_P0_DIR`: AS-IS 0x04u, TO-BE 0x00u로 읽혔으나 확실하지 않음.
    - `REG_PORT_P1_DIR` 0x13u, `REG_PORT_P1_PUDSEL` 0x10u, `REG_PORT_P2_PUDSEL` 0x00u는 두 캡처에서 같았습니다.
  - 해석: TO-BE에서 PUDEN(풀 활성화) 값이 바뀐 것으로 보이나 값을 읽지 못해 어떤 핀을 어떻게 바꿨는지는 확인하지 못했습니다.
- Rear TLE9877, Rear TLE9853의 SW 개선, SH3와 XTAL1의 GND 처리 방법(하드웨어 변경 여부)은 보고서에 없습니다.
## 재현·검증
- 이 건은 설정 누락을 조사한 것이어서 재현 절차가 없습니다. `reproduced: false`로 둡니다.
- 개선 후 측정(전압, 소비 전류) 결과는 보고서에 없습니다. 2쪽의 측정은 개선 전후 비교인지 개선 전 비교인지 보고서에 적혀 있지 않습니다.
- 보고서에 작성일, SW 버전, 보드 리비전이 없습니다.
## 근거
- Source ID: ECWF-006
- 위치: 슬라이드 1(현상, 전수 조사 표), 2(Pull Mode별 TP 전압 측정), 3(Front TLE9877 SW 개선 AS-IS/TO-BE)
- 요약인지 해석인지: 표와 문장은 요약. "해석"으로 표시한 부분은 이 노트의 해석입니다. 이미지는 OCR이라 참고용입니다.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]]
