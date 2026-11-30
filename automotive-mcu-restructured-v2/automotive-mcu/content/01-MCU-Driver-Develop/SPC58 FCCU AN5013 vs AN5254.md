---
id: COMPARE-ST-FCCU-001
title: "SPC58 FCCU AN5013 vs AN5254"
type: comparison
category: mcu-driver-develop
status: active
evidence_level: Supported
confidentiality: public
source_ids: [ST-001, ST-002]
last_verified: 2026-11-30
tags: [stmicroelectronics, spc5, fccu, functional-safety, comparison]
aliases: [SPC584Cx와 SPC58EHx FCCU 차이, AN5013 vs AN5254]
related: []
---
# SPC58 FCCU: AN5013과 AN5254 비교
## 비교 대상
- AN5013: SPC584Cx/SPC58ECx, 40 nm, Body, ASIL B, Rev 1, 2017-04-03. → [[AN5013 SPC584Cx SPC58ECx FCCU Fault Sources]]
- AN5254: SPC58EHx/SPC58NHx, 40 nm, ASIL D, Rev 1, 2019-02-08. → [[AN5254 SPC58EHx SPC58NHx FCCU Fault Sources]]
두 문서 모두 "개념은 같은 계열의 다른 디바이스에도 대부분 유효하다"고 적고 있습니다. 비교 결과는 두 문서의 문구와 표를 대조한 것이며 디바이스 간 하드웨어 차이를 직접 확인한 것은 아닙니다.
## 공통점
- 폴트 주입 방식이 같은 3종입니다: FCCU fake fault 인터페이스(`FCCU_RFF`), 모니터별 SW 절차, 주입 불가.
- 모든 폴트를 SW recoverable로 설정하라는 권장이 같습니다.
- SWT 타임아웃 폴트는 리셋으로만 지울 수 있고, SWT_CR의 ITR 필드에 따라 첫 번째 또는 두 번째 타임아웃에서 요청이 전달됩니다.
- 외부 EIN 폴트는 FCCU_CFG의 FCCU_SET_CLEAR 필드로 EOUT/EIN 루프백을 만들어 주입합니다.
- MEMU 오류는 MEMU DEBUG 레지스터로, FLASH ECC·인코딩 오류는 UTEST 블록의 Customer Programmable Detection 영역 접근으로 주입합니다.
## 차이점
| 항목 | AN5013 (SPC584Cx/SPC58ECx) | AN5254 (SPC58EHx/SPC58NHx) |
|---|---|---|
| 문서 표기 | 40 nm, Body, ASIL B | 40 nm, ASIL D |
| 코어 구성(폴트 표 기준) | CORE 0, CORE 2 | CORE 0, CORE 1, CORE 2 |
| Trip time | 안전 분석 가정 10시간을 문서에 명시 | 값은 문서에 없고 FMEDA가 보고 |
| 테스트 의무 문구 | 반응 경로 SW 테스트를 Trip time당 최소 1회 | 사용 중이고 테스트 가능한 채널마다 Trip time당 최소 1회 |
| FCCU 반응 확인 | 문서에 같은 요구 없음 | 입력 폴트 하나 이상에 대해 EOUT, 인터럽트, NMI, 리셋 요청을 확인해야 함 |
| 내부 반응 | 리셋 없음, IRQ, 짧은/긴 기능 리셋, NMI | 리셋 없음, IRQ, 긴/짧은 기능 리셋, Core 0로 NMI |
| fake fault 반응 | 반응을 마스크할 수 없다고 명시 | 같은 문구 없음 |
| 모니터 쪽 폴트 지우기 | 모니터별 방법(CLEAR 신호 또는 레지스터 쓰기) | SW 절차 폴트는 모니터에서 먼저 지운 뒤 `FCCU_RF_Sn` 해제. 펄스 표시는 생략 가능 |
| 주파수 게이트(IAHBG) 폴트 | 별도 절 없음 | 17건, 모두 주입 불가 |
| 추가 모듈 폴트 | — | INTC, Concentrator, Ethernet, FlexRay, Octal SPI, eMMC, USB, Zipwire |
| 디바이스 cut | 문서에 cut 구분 없음 | USB와 Zipwire는 Cut 1에만 있음 |
| 소절 기준 주입 분류 | fake fault 45, SW 절차 29, 주입 불가 18 (92건) | fake fault 39, SW 절차 35, 주입 불가 42 (116건) |
## 같은 기능, 다른 채널 번호
| 폴트 | AN5013 | AN5254 |
|---|---|---|
| SWT3 reset request | #17 | #15 |
| SWT2 reset request | #18 | #16 |
| SWT0 reset request | #20 | #18 |
| 외부 EIN 활성화 | #96 | #94 |
| 온도, LVD, HVD (PMC_DIG) | #0, #1, #2 | #0, #1, #2 |
SWT0처럼 같은 기능이어도 번호가 다릅니다. FCCU 설정 코드와 테스트 코드를 다른 디바이스로 이식할 때 채널 번호를 그대로 쓰면 다른 폴트를 설정하게 됩니다.
## 이식 시 확인할 것 (추론)
- 위 지침은 두 문서의 차이에서 끌어낸 해석(Inferred)입니다. 원문 문장이 아닙니다.
- 이식 대상 디바이스의 폴트 표(표 1)로 채널 번호 매핑표를 새로 만듭니다.
- 이식 후 "테스트 가능한 채널" 목록을 다시 만듭니다. 주입 불가 채널 수가 디바이스마다 다릅니다(소절 기준 18건 대 42건).
- 대상 디바이스의 Trip time은 해당 디바이스의 FMEDA로 확인합니다.
[[MCU Driver Develop Hub]]
