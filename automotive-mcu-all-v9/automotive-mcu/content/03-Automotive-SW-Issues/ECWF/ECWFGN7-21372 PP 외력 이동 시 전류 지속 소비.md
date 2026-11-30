---
id: NOTE-SWISSUE-008
title: "ECWFGN7-21372 PP 외력 이동 시 전류 지속 소비"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECWF GN7 와이퍼 제어기 SW (버전 미기재)]
issue_status: open
reproduced: false
source_ids: [ECWF-008]
last_verified: 2026-11-30
aliases: [ECWFGN7-21372, PP 외력 이동 전류 지속 소비]
tags: [sw-issue, ecwf, wiper, pp, ipp, stall, current-consumption, return-pp, auto-wiping, rotate-duty]
related: []
---
# ECWFGN7-21372 PP 외력 이동 시 전류 지속 소비
## 한눈에 보기
- 와이퍼가 PP(정지 위치)로 돌아가는 중 PP 부근에서 Stall이 나거나, PP에서 정지해 있는데 외력으로 위치가 밀리면 0A~5A 전류가 계속 출력됩니다.
- 보고서의 발생 과정은 "PP 복귀 → PP 확인 후 출력 정지 → 암블레이드 위치에 맞춰 모터 회전(PP 이탈) → PP 복귀 시도 반복"입니다.
- 개선안은 두 가지입니다. (1) PP 복귀 중 Stall 시 작은 Rotate Duty를 적용하고 복귀 시도 횟수를 세어 3회 후 정지, (2) IPP에서 PP로 복귀하던 중 Stall이 난 경우의 상태 천이를 `WIPE_STOP_IPP`로 바꿔 Auto Wiping이 IPP 복귀 후 시작되게 함. 개선 후 검증 결과는 보고서에 없습니다.
## 증상
- 현상 1(1쪽): PP 이동 중, PP~LRP 위치에서 Stall이 발생하면 0A~5A 전류가 지속 출력됩니다.
- 현상 2(1쪽): PP 정지 중 외력으로 이동하면 0A~5A 전류가 지속 출력됩니다.
- 발생 과정(1쪽 도식과 2쪽 그래프 설명):
  1. 암블레이드가 구속된 상태로 모터만 PP로 복귀합니다.
  2. 센서 각도로 PP를 확인하고 출력을 정지합니다.
  3. 암블레이드 위치에 맞춰 모터가 회전해 PP에서 이탈합니다.
  4. PP 이탈로 복귀를 다시 시도하고, 이 과정이 반복됩니다("이동반복").
  5. PP 복귀를 위한 전류가 계속 출력됩니다.
- 2쪽 캡처: Scope 트레이스에 `POSMR_O_Angle`과 `FBC_O_FeedbackDuty`가 표시되고 PP 정지(출력 정지), PP 이탈, PP 복귀 시도, PP 정지(출력 정지)가 주석으로 달려 있습니다. OCR로 읽힌 값은 각도 195.58, Duty 480(최대 1590)이며 참고용입니다.
- 4쪽 별도 현상: IPP에서 PP로 복귀하던 중 Stall로 정지한 뒤 Auto Wiping이 걸리면 PP로 복귀합니다(IPP→PP 시 Stall, 도식 라벨 "문제현상"은 "PP 복귀 후 AUTO WIPING 동작").
- 보고서는 PP, IPP, LRP를 풀어 쓰지 않습니다. 와이퍼 정지·중간 위치를 뜻하는 약어로 읽히나 정확한 정의는 확인하지 못했습니다.
## 원인
- 보고서가 서술하는 구조적 원인: PP 도달 후 출력을 끊는 로직과, 외력·암블레이드 연동으로 PP를 벗어나면 다시 복귀를 시도하는 로직이 만나 복귀 시도가 끝없이 반복됩니다. 복귀 시도를 제한하는 로직이 없었던 것으로 읽힙니다(해석).
- 4쪽 현상에서 Stall 시점에 `WIPE_STOP_PP`로 천이하는 것이 Auto Wiping 재개 위치를 PP로 만드는 원인으로 읽힙니다(해석). 이 상황이 왜 문제인지는 보고서에 없습니다.
- 전류 0A~5A의 범위가 어떤 구간(복귀 시도 시 Duty)에서 나오는지, 전류가 얼마나 오래 지속될 때 문제가 되는지는 보고서에 없습니다.
## 해결·우회
- 개선 1(3쪽 S/W Improvement 흐름도, 위치 기준으로 왼쪽 흐름과 오른쪽 흐름을 비교):
  - 왼쪽 흐름: PP 복귀 중 Stall → Small Rotate Duty 동작 → 암블레이드 구속 상태로 모터만 PP 복귀 → 암블레이드 위치에 맞춰 PP 이탈 → Duty 초과 시(Yes) PP 이탈로 복귀 시도.
  - 오른쪽 흐름: 같은 순서이지만 끝이 "PP 위치 이탈로 복귀 3회 시도 후 정지"입니다.
  - 표의 TO-BE 칸 문구: "Rotate Duty값 적용 / PP 위치 이탈로 인한 복귀 시 Count 추가".
  - 해석: 오른쪽 흐름이 개선안이며, 복귀 시도를 카운트해 3회로 제한하는 것으로 읽힙니다. 왼쪽이 AS-IS인지는 표의 AS-IS 칸이 비어 있어 확정하지 못했습니다.
  - Rotate Duty 설정값(OCR, 신뢰도 보통): `ROTATE_MIN_DUTY` 3200, `ROTATE_MAX_DUTY` 8004. 단위와 스케일은 보고서에 없고, 2쪽 트레이스의 Duty(최대 1590)와 같은 스케일인지 확인하지 못했습니다. 이 값이 AS-IS 쪽 설정인지 TO-BE 쪽 설정인지도 위치만으로는 확정하기 어렵습니다.
- 개선 2(4~5쪽): Stall 후 상태 천이 변경. 5쪽의 코드 2장은 OCR로 읽었으며 다음과 같습니다.
  - 왼쪽 코드(문제현상 쪽으로 읽음): 이전 상태가 `WIPE_RETURN_IPP_PP` 또는 `WIPE_RETURN_PP`이면 `DWS_O_WipeStatus_u8 = WIPE_STOP_PP`, `DWS_ITN_CurrBlockCnt = 0`, `DWS_ITN_SNOW_PP_Flag = SET`, `Cir_Detect_Block()`(OCR 판독 그대로, 함수명은 원본 확인 필요)을 호출합니다.
  - 오른쪽 코드(개선책 쪽으로 읽음): 이전 상태가 `WIPE_RETURN_PP`이면 `WIPE_STOP_PP`로, `WIPE_RETURN_IPP_PP`이면 `WIPE_STOP_IPP`로 천이하고 나머지 처리는 같습니다. 코드 주석에는 "IPP 이동중 SNOW 감지 시 STOP PP or STOP IPP 상태 천이 할지 고민"이라고 적혀 있어, 이 방향이 확정인지 검토 중인지 보고서만으로는 알 수 없습니다.
  - 조건: `AUTO Mode == SET`(5쪽).
- 두 코드의 어느 쪽이 개선 전인지는 도식 라벨 위치로 판단한 것이며 확실하지 않습니다.
## 재현·검증
- 재현 절차와 환경(차량, 노면, SW 버전)은 보고서에 없어 `reproduced: false`로 둡니다.
- 개선 후 전류 측정, 복귀 3회 후 정지 동작의 확인, IPP 천이 변경 후 Auto Wiping 동작 확인은 보고서에 없습니다. 3회 제한 후 정지한 상태에서 다시 구동하는 조건도 없습니다.
- 4쪽 캡처 1장(IPP→PP 시 Stall)은 이미지에서 내용을 판독하지 못했습니다.
## 근거
- Source ID: ECWF-008
- 위치: 슬라이드 1(현상, 발생 과정), 2(트레이스), 3(개선 1 흐름도, Rotate Duty), 4(IPP→PP Stall 현상), 5(개선 2 흐름도, 코드)
- 요약인지 해석인지: 요약. "해석"으로 표시한 부분은 이 노트의 해석입니다. 코드 값은 OCR이라 원본 확인이 필요합니다.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]] · [[ECWFME1-562 Under PP 현상 발생]]
