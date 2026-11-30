---
id: NOTE-ST-001
title: "AN5013 SPC584Cx SPC58ECx FCCU Fault Sources"
type: reference
category: mcu-driver-develop
status: active
evidence_level: Supported
confidentiality: public
source_ids: [ST-001]
last_verified: 2026-11-30
tags: [stmicroelectronics, spc5, spc584c, spc58ec, fccu, functional-safety, fault-injection, application-note]
aliases: [AN5013, SPC584Cx FCCU, SPC58ECx FCCU]
related: []
---
# AN5013 — SPC584Cx/SPC58ECx FCCU 폴트 소스와 반응
## 문서 정보
- 제조사: STMicroelectronics
- 문서: AN5013 Application note, DocID030348 Rev 1 (49쪽)
- 발행: 2017-04-03 (개정 이력의 Rev 1 최초 발행일. 표지는 "April 2017")
- 대상 디바이스: SPC584Cx/SPC58ECx (문서 표기: 40 nm, Body, ASIL B)
- 기준 문서: SPC584Cx Microcontroller Reference Manual, DocID028117 (RM0407)
- 확인 범위: 사용자가 제공한 PDF 사본 49쪽 전체의 텍스트. 그림(블록도)은 텍스트로 읽히지 않아 확인하지 못했습니다.
- 공식 사이트(st.com)의 동일 문서와는 대조하지 못했습니다. 이 때문에 근거 수준을 Supported로 둡니다.
## 이 문서가 다루는 것
FCCU(Fault Collection and Control Unit)로 들어오는 폴트 입력 소스를 나열합니다. 각 소스에 대해 오류 반응 경로(error reaction path)의 무결성을 확인하는 방법과 권장 폴트 주입 방법을 설명합니다. 문서는 "이 문서의 개념 대부분은 40 nm와 55 nm SPC5 32비트 차량용 MCU 계열의 다른 디바이스에도 유효하다"고 밝힙니다. 참조 코드가 있다고 적혀 있지만 이 PDF에는 포함되어 있지 않습니다.
## 핵심 규칙 (원문 기준)
- FCCU는 CPU 개입 없이 디바이스를 safe state로 옮길 수 있습니다. safe state의 정의는 safety manual에 있습니다.
- FCCU와 오류 반응 경로 전체는 잠재 고장(latent failure)에 취약합니다. 따라서 안전 개념은 오류 반응을 검증하는 소프트웨어 테스트를 요구하며, 사용자는 이 테스트를 **Trip time당 최소 1회** 실행해야 합니다.
- 안전 분석은 Trip time을 **10시간**으로 가정합니다 (원문 각주 b).
- 일부 모니터는 오류 반응 경로를 테스트할 수 없습니다.
- 안전 애플리케이션을 시작하기 전에 FCCU 입력 폴트마다 적절한 반응을 설정해야 합니다. 기본 설정은 Reference Manual의 "FCCU registers reset values" 항목에 있습니다.
- 가능한 내부 반응: 리셋 없음, IRQ, 짧은 기능 리셋(short functional reset), 긴 기능 리셋(long functional reset), NMI. 내부 반응은 입력별로 따로 설정할 수 있습니다.
- 외부 반응: EOUT(Error out) 신호. FCCU가 코어 개입 없이 EOUT 핀을 제어합니다.
- FOSU(FCCU output supervision unit)가 FCCU의 무결성을 감시합니다. FCCU가 활성화된 폴트에 반응하기 전에 내부 카운터가 타임아웃되면 FOSU가 파괴적 리셋(destructive reset)을 일으킵니다. FOSU는 사용자 설정이 필요 없고, 기능 리셋은 FCCU에 영향을 주지 않습니다.
## 폴트 주입 방식 3종
| 구분 | 방식 | 특징 |
|---|---|---|
| 1 | FCCU fake fault 인터페이스 | `FCCU_RFF` 레지스터에 쓰기. 해당 반응은 마스크할 수 없습니다. 모니터에 SET 신호가 있으면 모니터 안에서 폴트 이벤트가 만들어집니다. SET 신호가 없는 모니터는 FCCU 반응에만 영향을 줍니다. |
| 2 | SW 절차로 폴트 유발 | 모니터별 방법을 씁니다(아래 표). |
| 3 | 주입 불가 | 사용자가 테스트할 수 없습니다. |
폴트를 모니터에서 직접 지우려면 선택 신호인 CLEAR가 있어야 합니다. `FCCU_RF_Sn` 상태 비트가 해제되면 소프트웨어가 폴트를 정상적으로 지웠다는 뜻입니다. 일부 모니터에는 CLEAR 신호가 없고, 이때는 모니터의 특정 레지스터에 쓰기로 지웁니다. 폴트 표시는 모니터에 따라 펄스(edge) 또는 일정한 값(level)입니다.
### HW recoverable과 SW recoverable
- HW recoverable: 모니터가 폴트 표시를 유지하는 동안 FCCU의 폴트 상태도 유지됩니다. 모니터가 지우면 FCCU 상태도 같이 지워집니다.
- SW recoverable: 모니터가 폴트 표시를 해제해도 소프트웨어가 지울 때까지 FCCU의 폴트 상태가 유지됩니다.
- 문서의 일반 권장: **모든 폴트를 SW recoverable로 설정**합니다. HW recoverable에서는 상태 플래그가 자동으로 지워져 애플리케이션이 폴트에 제대로 반응하지 못할 수 있다고 적혀 있습니다.
## 모듈별 폴트 주입 방법 (소절 단위 집계)
원문 3장의 소절(3.x.y) 하나를 한 건으로 셌습니다. 소절 하나가 폴트 번호 두 개를 묶는 경우도 있어서 채널 수와는 다릅니다. 합계는 92개 소절이며 fake fault 45, SW 절차 29, 주입 불가 18입니다.
| 모듈(원문 절) | fake fault | SW 절차 | 주입 불가 |
|---|---|---|---|
| PMC_DIG (3.1) | 1 | 0 | 4 |
| SSCM/FLASH (3.2) | 0 | 0 | 1 |
| STCU (3.3) | 3 | 0 | 0 |
| GLUE LOGIC (3.4) | 1 | 1 | 0 |
| DMA (3.5) | 2 | 0 | 0 |
| FLASH/PFLASHC (3.6) | 0 | 5 | 1 |
| SWT (3.7~3.8) | 0 | 2 | 0 |
| MEMU (3.9) | 0 | 9 | 0 |
| IMA (3.10) | 0 | 1 | 0 |
| SMPU (3.11) | 0 | 1 | 1 |
| CORE 0 (3.12) | 13 | 1 | 0 |
| CORE 2 (3.13) | 13 | 1 | 0 |
| PLLDIG (3.14) | 0 | 2 | 0 |
| CMU (3.15) | 0 | 3 | 1 |
| XBIC (3.16) | 0 | 1 | 0 |
| PRAM (3.17) | 2 | 0 | 2 |
| TCU (3.18) | 0 | 0 | 4 |
| AIPS (3.19) | 0 | 2 | 2 |
| MC_RGM (3.20) | 0 | 0 | 1 |
| Compensation cells (3.21) | 1 | 0 | 0 |
| Platform (3.22) | 9 | 0 | 1 |
이 표는 원문의 "The user can inject / can't inject" 문장을 규칙으로 분류한 결과입니다. 원문과 한 줄씩 대조한 값이 아니므로, 특정 채널의 주입 방법은 반드시 원문 해당 소절로 확인해야 합니다.
### 대표적인 SW 절차 주입 방법
| 대상 | 원문이 제시한 방법 |
|---|---|
| MEMU 오류(#21~#29 계열 9건) | MEMU DEBUG 레지스터를 사용하는 SW 절차 |
| FLASH ECC·인코딩 관련(5건) | UTEST 블록 안 Customer Programmable Detection 영역의 FLASH 주소에 접근하는 SW 절차 |
| SWT3(#17), SWT2(#18), SWT0(#20) | 해당 SWT를 활성화하고 서비스하지 않는 SW 절차. 이 폴트 요청은 **리셋으로만 지울 수 있습니다.** |
| 외부 EIN 활성화(#96) | FCCU_CFG 레지스터의 FCCU_SET_CLEAR 필드로 EOUT을 구동해 EOUT/EIN 루프백을 만드는 SW 절차 |
| CMU 주파수 범위 이상(#52~#54) | 감시 임계값을 잘못 설정하는 SW 절차 |
| PLL Loss of Lock(#49, #50) | PLL 설정을 실행 중에 바꿔 락을 잃게 하는 SW 절차 |
| SMPU가 접근을 정상 거부(#34) | SMPU 설정이 허용하지 않는 메모리 주소에 접근하는 SW 절차 |
| IMA SoC Active(#30) | 관련 FCCU 오류 입력을 끄지 않은 채 IMA로 메모리 주소에 접근하는 SW 절차 |
SWT 폴트는 SWT_CR 레지스터의 ITR 필드가 0이면 첫 번째 타임아웃에서, 1이면 연속 두 번째 타임아웃에서 요청이 전달됩니다(원문 각주 j).
## 주입할 수 없는 폴트의 예
PMC_DIG의 온도(#0), LVD(#1), HVD(#2), DCF Safety Error(#3), SSCM/STCU 전송 오류 또는 FLASH 초기화 오류(#5), FLASH reset error(#16), XOSC 관련(#51), TCU 테스트 회로 활성화 Group 1~4(#78~#81), AIPS 게이트웨이 모니터(#88, #90), Safe Mode Entry Indication(#94) 등이 원문에서 "주입 불가"로 분류됩니다. 사용자는 이 폴트들의 반응 경로를 테스트할 수 없습니다.
## MCU 소프트웨어 개발 시 활용
아래는 문서 내용을 개발 업무에 옮긴 활용 지침이며 원문에 그대로 있는 문장은 아닙니다.
- FCCU 초기화 코드에서 폴트마다 반응(IRQ, 리셋, NMI, EOUT)과 SW recoverable 설정을 명시하고, 리셋값에 의존하지 않습니다.
- Trip time 안에 실행할 FCCU 반응 경로 테스트 목록을 만들 때, 3장의 소절별 분류에서 fake fault와 SW 절차 항목을 후보로 삼고, 주입 불가 항목은 안전 분석(FMEDA)이 어떻게 다루는지 별도로 확인합니다.
- fake fault로 SET 신호가 없는 모니터를 시험하면 모니터와 FCCU 사이 연결 무결성은 확인되지 않고 FCCU 반응만 확인됩니다.
- 같은 기능의 폴트 번호가 디바이스마다 다릅니다. [[AN5254 SPC58EHx SPC58NHx FCCU Fault Sources]]와 비교하면 SWT0가 AN5013에서는 #20, AN5254에서는 #18입니다. 다른 디바이스의 채널 번호를 그대로 쓰지 않습니다.
## 한계
- 레지스터 비트 위치, 주소, 테스트 코드는 이 문서에 없고 Reference Manual(RM0407)에서 확인해야 합니다.
- 이 문서는 SPC584Cx/SPC58ECx 기준입니다. 다른 SPC5 디바이스에는 "개념은 유효"하다고만 적혀 있으므로 채널 번호와 모니터 구성은 해당 디바이스의 문서로 다시 확인합니다.
- 안전 분석의 Trip time(10시간)은 이 문서의 가정입니다. 실제 프로젝트의 값은 해당 디바이스의 safety manual과 FMEDA로 확인합니다.
[[MCU Driver Develop Hub]]
