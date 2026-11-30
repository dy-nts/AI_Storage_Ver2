---
id: NOTE-ST-002
title: "AN5254 SPC58EHx SPC58NHx FCCU Fault Sources"
type: reference
category: mcu-driver-develop
status: active
evidence_level: Supported
confidentiality: public
source_ids: [ST-002]
last_verified: 2026-11-30
tags: [stmicroelectronics, spc5, spc58eh, spc58nh, fccu, functional-safety, fault-injection, application-note]
aliases: [AN5254, SPC58EHx FCCU, SPC58NHx FCCU]
related: []
---
# AN5254 — SPC58EHx/SPC58NHx FCCU 폴트 소스와 반응
## 문서 정보
- 제조사: STMicroelectronics
- 문서: AN5254 Application note, Rev 1 (54쪽)
- 발행: 2019-02-08 (개정 이력의 Rev 1 최초 발행일. 표지는 "February 2019")
- 대상 디바이스: SPC58EHx/SPC58NHx (문서 표기: 40 nm, ASIL D)
- 함께 보라고 명시된 문서: SPC58EHx/SPC58NHx Microcontroller Reference Manual, SPC58EHx/SPC58NHx errata sheet
- 확인 범위: 사용자가 제공한 PDF 사본 54쪽 전체의 텍스트. 그림(블록도)은 텍스트로 읽히지 않아 확인하지 못했습니다.
- 공식 사이트(st.com)의 동일 문서와는 대조하지 못했습니다. 이 때문에 근거 수준을 Supported로 둡니다.
## 이 문서가 다루는 것
FCCU 입력 폴트 소스와 각 소스의 오류 반응 경로 확인 방법, 권장 폴트 주입 방법을 설명합니다. 표 1은 채널 번호 0~127 범위의 FCCU 입력을 나열합니다. 문서는 개념 대부분이 40 nm와 55 nm SPC5 32비트 차량용 MCU 계열의 다른 디바이스에도 유효하다고 밝힙니다.
## 핵심 규칙 (원문 기준)
- 안전 개념은 FCCU 오류 반응 경로를 검증하는 소프트웨어 테스트를 요구합니다. 사용자는 **사용 중이고 테스트 가능한 FCCU 채널마다** 이 테스트를 Trip time당 최소 1회 실행해야 합니다.
- Trip time 값은 이 문서에 없고, FMEDA가 안전 분석에서 고려한 값을 보고합니다(원문 각주 b).
- 안전 개념은 Mode Entry의 Safe Mode를 safe state로 보지 않습니다. 고려하는 safe state는 safety manual에 있습니다(원문 각주 a).
- 반응 경로 테스트 절차에는 FCCU의 반응(EOUT, 인터럽트, NMI, 리셋 요청)을 **입력 폴트 하나 이상에 대해** 확인하는 단계를 포함해야 합니다.
- 가능한 내부 반응: 리셋 없음, IRQ, 긴 또는 짧은 기능 리셋, Core 0로의 NMI. 외부 반응은 EOUT 신호입니다.
- 사용자는 폴트마다 반응을 설정해야 합니다. 기본 설정은 Reference Manual의 "FCCU register reset values" 항목에 있습니다.
- 일반 권장: 모든 폴트를 **SW recoverable**로 설정합니다. HW recoverable은 상태 플래그가 자동으로 지워져서 애플리케이션이 폴트에 적절히 반응하지 못할 수 있다고 적혀 있습니다.
## 폴트 주입 방식 3종과 지우는 방법
| 구분 | 주입 | 지우기 |
|---|---|---|
| 1. fake fault | `FCCU_RFF` 레지스터에서 시험할 채널의 비트를 1로 씁니다. | 모니터에 CLEAR 신호가 있으면 모니터에서 직접 지웁니다. `FCCU_RF_Sn` 상태 비트가 해제되면 정상적으로 지워진 것입니다. |
| 2. SW 절차 | 모니터의 특정 레지스터에 쓰거나 SW 절차를 씁니다(예: ECC 오류 주입, 잘못된 임계값 설정). | 모니터에서 폴트 표시를 먼저 지우고, 그다음에 해당 `FCCU_RF_Sn` 상태 비트를 해제합니다. 폴트 표시가 펄스인 모니터는 모니터 쪽을 지울 필요가 없습니다(원문 각주 h). |
| 3. 주입 불가 | 연결을 테스트할 수 없습니다. 안전 분석이 이 한계를 고려하고 평가합니다. | 해당 없음 |
SET/CLEAR 신호가 없는 모니터에서 fake fault를 쓰면 `FCCU_RFF` 쓰기가 모니터에는 영향이 없고 FCCU 반응에만 영향을 줍니다. 이 경우 FCCU의 반응은 디버그할 수 있지만 모니터와 FCCU 사이 연결의 무결성은 확인할 수 없습니다.
## 모듈별 폴트 주입 방법 (소절 단위 집계)
원문 3장의 소절(3.x.y) 하나를 한 건으로 셌습니다. 합계는 116개 소절이며 fake fault 39, SW 절차 35, 주입 불가 42입니다. 같은 문단이 여러 소절 제목을 묶는 경우(예: IAHBG 17건, SMPU 4건씩 2묶음)에는 그 문단의 설명을 각 소절에 적용했습니다.
| 모듈(원문 절) | fake fault | SW 절차 | 주입 불가 |
|---|---|---|---|
| PMC_DIG (3.1) | 1 | 0 | 4 |
| SSCM/FLASH (3.2) | 0 | 0 | 2 |
| STCU (3.3) | 3 | 0 | 0 |
| GLUE LOGIC (3.4) | 1 | 1 | 0 |
| IAHBG (3.5) | 0 | 0 | 17 |
| DMA (3.6) | 2 | 0 | 0 |
| FLASH/PFLASHC (3.7) | 1 | 4 | 2 |
| SWT (3.8) | 0 | 8 | 0 |
| MEMU (3.9) | 0 | 9 | 0 |
| IMA (3.10) | 0 | 1 | 0 |
| SMPU (3.11) | 0 | 4 | 4 |
| CORE 0 (3.12) | 6 | 1 | 1 |
| CORE 1 (3.13) | 6 | 1 | 1 |
| CORE 2 (3.14) | 6 | 1 | 0 |
| PLLDIG (3.15) | 0 | 1 | 0 |
| CMU (3.16) | 0 | 3 | 1 |
| XBIC (3.17) | 0 | 1 | 0 |
| PRAM (3.18) | 4 | 0 | 0 |
| TCU (3.19) | 0 | 0 | 1 |
| AIPS (3.20) | 0 | 0 | 6 |
| MC_RGM (3.21) | 0 | 0 | 1 |
| Compensation cells (3.22) | 0 | 0 | 1 |
| INTC (3.23) | 2 | 0 | 0 |
| Concentrator (3.24) | 1 | 0 | 1 |
| Ethernet (3.25) | 1 | 0 | 0 |
| FlexRay (3.26) | 1 | 0 | 0 |
| eMMC (3.28) | 1 | 0 | 0 |
| USB (3.29) | 1 | 0 | 0 |
| Zipwire (3.30) | 2 | 0 | 0 |
Octal SPI(3.27)는 소절 번호 없이 "Octal SPI EDC after ECC error (Fault #105)" 하나만 있고 fake fault로 주입합니다. 위 표에는 들어 있지 않습니다.
이 표는 원문의 "The user can inject / can't inject" 문장을 규칙으로 분류한 결과입니다. 원문과 한 줄씩 대조한 값이 아니므로 특정 채널의 주입 방법은 반드시 원문 해당 소절로 확인해야 합니다.
### 대표적인 주입 방법
| 대상 | 원문이 제시한 방법 |
|---|---|
| STCU BIST 서명 오류(#6, #7), 온라인 자체 시험 오동작(#8) | fake fault 인터페이스. STCU가 복구 가능 또는 복구 불가 폴트를 내도록 하는 설정은 DCF 레코드로 프로그래밍합니다. |
| STCU #8 | STCU_RUNSW 레지스터의 RUNSW 필드가 0인데 온라인 자체 시험이 활성화되면 STCU가 감지해 FCCU로 전달합니다. |
| 외부 EIN 활성화(#94) | FCCU_CFG 레지스터의 FCCU_SET_CLEAR 필드로 EOUT을 구동해 EOUT/EIN 루프백을 만드는 SW 절차 |
| SWT0(#18) | SWT0를 활성화하고 서비스하지 않는 SW 절차. 이 폴트 요청은 **리셋으로만 지울 수 있습니다.** |
| MEMU 오류(9건) | MEMU DEBUG 레지스터를 사용하는 SW 절차 |
| FLASH 관련 일부(3건) | UTEST 블록 안 Customer Programmable Detection 영역의 FLASH 주소에 접근하는 SW 절차 |
| FLASH 인코딩 오류(#58, #64) | 주소 인코딩 오류를 주입하면 PFLASHC로 가는 주소 피드백도 틀어지므로 주소 피드백 오류(#59, #65)도 함께 FCCU로 전달됩니다(원문 각주 q). |
| SMPU가 접근을 정상 거부(#31, #32, #107, #98) | SMPU 설정이 허용하지 않는 메모리 주소에 접근하는 SW 절차 |
| CMU 주파수 이상 | 감시 임계값을 잘못 설정하는 SW 절차 |
| IAHBG 주파수 오류 17건(#10, #13, #14, #75, #77~#79, #118~#127) | 주입할 수 없음 |
| SMPU가 접근을 잘못 거부(#29, #30, #108, #99) | 주입할 수 없음 |
SWT 폴트는 SWT_CR 레지스터의 ITR 필드가 0이면 첫 번째 타임아웃에서, 1이면 연속 두 번째 타임아웃에서 요청이 전달됩니다(원문 각주 r).
## 디바이스 cut에 따른 차이
- USB 모듈은 디바이스의 **Cut 1에만** 있습니다(원문 3.29).
- Zipwire 모듈 2개도 **Cut 1에만** 있습니다(원문 3.30).
- 표 1의 한 채널에는 "Only for cut 1. In the cut 2 of the device this functionality is not available and the channel is not connected."라는 각주가 붙어 있습니다.
- 사용하는 칩의 cut을 확인하고, Cut 2에서 연결되지 않은 채널은 FCCU 테스트 목록에서 제외해야 하는지 안전 분석과 대조합니다.
## MCU 소프트웨어 개발 시 활용
아래는 문서 내용을 개발 업무에 옮긴 활용 지침이며 원문에 그대로 있는 문장은 아닙니다.
- FCCU 반응 경로 테스트 대상은 "사용 중이고 테스트 가능한" 채널입니다. 사용하지 않는 채널과 주입 불가 채널을 목록에서 구분해 두고, 근거를 안전 분석 문서에 연결합니다.
- fake fault 테스트가 통과해도 SET 신호가 없는 모니터는 연결 무결성을 확인하지 못합니다. 이 점을 테스트 결과 판정 기준에 적습니다.
- SW 절차로 주입한 폴트는 모니터에서 지운 다음에 `FCCU_RF_Sn`을 해제하는 순서를 지킵니다. SWT 폴트는 리셋 없이는 지워지지 않으므로 테스트 순서와 리셋 계획을 같이 설계합니다.
- 다른 디바이스의 채널 번호와 섞이지 않게 합니다. [[AN5013 SPC584Cx SPC58ECx FCCU Fault Sources]]와 비교하면 SWT0가 AN5013에서는 #20, AN5254에서는 #18입니다.
## 한계
- 레지스터 주소와 비트 정의는 이 문서에 없고 Reference Manual과 errata에서 확인해야 합니다.
- 문서는 Rev 1만 있고 이후 개정 여부는 확인하지 못했습니다. errata가 FCCU 동작에 영향을 주는지 별도로 확인해야 합니다.
- Trip time 값은 이 문서에 없습니다.
[[MCU Driver Develop Hub]]
