---
id: NOTE-IFX-013
title: "TLE994x 5x Getting Started"
type: reference
category: mcu-driver-develop
status: active
evidence_level: Supported
confidentiality: public
source_ids: [IFX-013]
published: 2024-08-02
last_verified: 2026-11-30
tags: [infineon, motix, tle994x, tle995x, application-note, debugger, pdl, device-configurator, nvm]
aliases: [TLE994x/5x Getting Started AN, Z8F80638345]
related: []
---
# TLE994x/5x Getting Started 응용노트 (Rev. 1.10)
## 문서 정보
- 제조사: Infineon Technologies
- 문서: Application note "TLE994x/5x Getting Started", 문서 번호 Z8F80638345, Revision 1.10, 2024-08-02
- 개정 이력: Rev 1.0은 2024-05-15 최초 발행, Rev 1.1은 2024-08-02에 1.2.3, 2.3, 2.4, 2.5, 3장을 추가
- 분량: 13쪽. 표지와 각 쪽에 "Confidential" 표기가 있습니다.
- 용도: 데이터시트, User Manual, Firmware Reference Manual과 함께 쓰는 입문 문서입니다. 독자는 TLE994x/5x를 평가하는 임베디드 HW·SW 개발자입니다.
- 확인 범위: 사용자가 제공한 PDF 사본 13쪽 전체의 텍스트. 그림 2건(ULINK2 개조, J-Link 패치 폴더)은 텍스트로 읽히지 않았습니다.
- infineon.com에서 공개된 문서가 아니므로 공식 사이트와 대조하지 못했습니다. 이 때문에 근거 수준을 Supported로 둡니다.
## 디버거 (1장)
- SWD로 플래시와 디버그를 하는 외부 디버거로 Keil ULINK2, Segger J-Link, Infineon XMC-Link를 권장합니다.
- 온보드 J-Link 디버거는 DUT 보드 버전 0.3에 없고, TLE99xx Motherboard에서 2024년 3분기에 제공될 예정이라고 적혀 있습니다(작성 시점 표현).
- **ULINK2:** 기본 케이블이 ARM 20핀(10x2, 2.54 mm)인데 DUT 보드는 ARM 10핀(5x2, 1.27 mm) 헤더라서, 케이블을 바꾸는 하드웨어 개조가 필요합니다(하우징 나사 제거, 10x2 케이블 제거, 5x2 SWD 케이블 연결, 재조립).
- **J-Link:** 이 제품은 Segger가 아직 공식 지원하지 않아 패치 파일이 필요합니다. 절차는 압축 해제, 관리자 권한 활성화, Segger 드라이버 폴더에 복사(기본 위치 `C:\Program Files\SEGGER\Jlink`), 같은 폴더의 `JLinkDLLUpdater.exe` 실행입니다. 패치 파일은 Infineon 내부 포털에서 받는 것으로 적혀 있어 이 노트에는 주소를 적지 않았습니다.
- **XMC-Link:** 사용 전에 XMC-Link 펌웨어를 갱신해 Cortex-M23 지원을 추가해야 합니다(J-Link 설치 위치의 `JLink.exe`로 수행).
## XMC-Link 사용 시 기동 실패 주의 (1.2.3)
- AA step Errata(Product Errata 1.1)와 XMC-Link를 함께 쓰면 일부 응용에서 기동 후 동작에 실패할 수 있습니다.
- 원인으로 XMC-Link와 TLE99x4/5x AA step 모두 TMS 핀에 기본 풀다운 저항이 없다는 점이 제시됩니다.
- 증상은 응용 SW가 일반 모드에서는 실행되지 않고 디버그 모드에서만 실행되는 형태입니다. 워치독 서비스 오류로도 같은 증상이 나올 수 있다고 함께 적혀 있습니다.
- 대응은 TMS와 GND 사이에 외부 4.7 kΩ 풀다운 저항을 두거나 J-Link base/pro 같은 다른 디버거를 쓰는 것입니다. [[TLE994x TLE995x Datasheet]]의 BOM 예시도 TMS/SWDIO 풀다운 4.7 kΩ을 둡니다.
## PDL과 도구 (2장)
- PDL(Peripheral Driver Library)은 Infineon Low Level Driver의 후속입니다. 최신 버전은 0.8.1이고, 입수하려면 Infineon 현지 지원에 연락해 접근 권한을 받은 뒤 Infineon Developer Center에서 "MOTIX™ Peripheral Driver Library for TLE994/5x"를 내려받습니다.
- 정적 장치 설정은 Infineon Config Wizard 대신 Infineon Device Configurator(문서 표기 버전 5.0.0.90)를 씁니다. Keil µVision에 내장하려면 설치 후 Device Configurator를 한 번 열어야 합니다.
- CMSIS pack은 Pack Installer의 File > Import로 설치합니다. 팩 파일을 더블클릭해 설치하거나 파일명을 바꾸면 Arm 팩 설치 프로그램 버그 때문에 레지스터 뷰가 나타나지 않을 수 있습니다.
- Device Configurator의 Systems 탭으로 개발할 때(예: PMU에서 VDDSNS 활성화)는 생성 소스 4개(`ifxcfg_system.c`, `ifxcfg_peripherals.c`, `ifxcfg_pins.c`, `ifxcfg.c`)를 프로젝트에 수동으로 추가해야 합니다. 원문 파일명 표기에 철자 오류가 있어 실제 생성 파일명은 프로젝트에서 확인하세요.
- 최신 Errata 중 "Halt after reset does not work" 항목을 확인하라는 주의가 있습니다.
- PDL 0.8.1 릴리스 노트에는 ADC12 시퀀서 설정의 SFR 타입 오류, SCU 초기화 순서, LIN break 필드 최소 길이 반영, 48 KB 이상 플래시 쓰기 허용 같은 수정 항목이 있습니다.
## 인터럽트 노드 활성화 (2.4)
- 현재 PDL에는 Arm 전용 레지스터(인터럽트 노드별 enable·status 비트필드)가 없습니다. 인터럽트 노드는 Arm API로 켜고 끕니다.
- 원문 코드 예시에는 `__NVIC_EnableIRG`, `__NVIC_DisableIRG`로 적혀 있습니다. CMSIS의 표준 이름은 `__NVIC_EnableIRQ`, `__NVIC_DisableIRQ`이므로 원문의 오타로 보이며, 실제 코드에서는 CMSIS 헤더의 이름을 확인해야 합니다. (이 판단은 이 노트의 추정이며 원문이 명시한 것은 아닙니다.)
- `IRQn_Type` 열거형은 `tle9954_w40.h`에 있고, Cortex-M23 코어 예외 번호(Reset -15, NMI -14, HardFault -13, SVCall -5, PendSV -2, SysTick -1)와 주변장치 인터럽트 번호(예: PMU_INP0_IRQn = 0, MCU_INP0_IRQn = 2)로 구성됩니다.
## 메모리 영역 섹터 크기 (3장)
- NVM은 UCODE, UBSL, UDATA, EEPROM 4개 세그먼트로 나뉘고, 사용자가 세그먼트별 섹터 수를 정합니다. 섹터 1개는 2 kB입니다.
| NVM 세그먼트 | 48 kB 변형 기본값 | 72 kB 변형 기본값 |
|---|---|---|
| UCODE | 21 | 33 |
| UBSL | 1 | 1 |
| UDATA | 0 | 0 |
| EEPROM | 2 | 2 |
| 합계 | 24 | 36 |
- 합계는 이 노트가 계산한 값이며 원문 표에는 합계 행이 없습니다. 원문 주의 문구가 "할당 섹터의 총합은 72 kB 변형에서 36, 48 kB 변형에서 24여야 한다"고 적고 있어 위 합계와 일치합니다.
- **중요 주의:** 총합이 이보다 많거나 적으면 FW가 look-up 상태에 빠지고, A11 설계 step에서는 vector catch가 동작하지 않아 복구할 수 없다고 합니다.
## 개발 적용 시 확인할 점
아래는 이 문서를 읽고 제안하는 검토 항목이며, 보드 시험 결과가 아닙니다.
- 링커 스크립트나 Device Configurator에서 세그먼트 섹터 수를 바꿀 때는 총합 36(72 kB) 또는 24(48 kB)를 유지하는지 빌드 전에 점검합니다. 총합 오류는 복구가 불가능할 수 있습니다.
- [[TLE994x TLE995x Datasheet]]의 품번 표에는 72 KB 제품만 있습니다. 48 kB 변형을 쓸 때는 해당 변형의 데이터시트를 따로 구해야 합니다.
- 이 문서는 AA step과 A11 설계 step을 언급하지만 step별 차이를 정리하지 않습니다. 사용 중인 실리콘 step의 Errata를 먼저 확인합니다.
- 원문이 "Confidential"로 표기되어 있으므로, 이 노트는 내부 포털 주소와 이슈 번호를 적지 않았고 절차와 주의 사항만 요약했습니다. 공개 저장소 반영 전에 배포 조건을 확인하세요.
## 날짜 확인 필요
- 문서 날짜는 2024-08-02입니다. PDF 메타데이터의 생성일도 2024-08-02이고, 개정 이력의 Rev 1.1 날짜와 같습니다.
- 본문의 "2024년 3분기 제공 예정" 표현은 작성 시점 기준이며 이후 제공 여부는 확인하지 못했습니다.
[[Infineon Collection]] · [[MCU Driver Develop Hub]] · [[TLE994x TLE995x Datasheet]] · [[TLE994x TLE995x Datasheet Addendum]]
