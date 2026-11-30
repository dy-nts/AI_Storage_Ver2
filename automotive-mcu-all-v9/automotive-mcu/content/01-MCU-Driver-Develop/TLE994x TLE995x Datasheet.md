---
id: NOTE-IFX-011
title: "TLE994x TLE995x Datasheet"
type: reference
category: mcu-driver-develop
status: active
evidence_level: Supported
confidentiality: public
source_ids: [IFX-011]
published: 2025-07-07
last_verified: 2026-11-30
tags: [infineon, motix, tle994x, tle995x, cortex-m23, lin, bldc, datasheet]
aliases: [TLE994x, TLE995x, TLE9944, TLE9954, MOTIX TLE994x/TLE995x]
related: []
---
# TLE994x/TLE995x 데이터시트 (Rev. 1.00)
## 문서 정보
- 제조사: Infineon Technologies
- 문서: MOTIX™ TLE994x/TLE995x Datasheet, 문서 번호 Z8F80225297, Rev. 1.00, 표지 날짜 2025-07-07 (개정 이력에는 "Initial version"만 있음)
- 제목: Microcontroller with LIN and NFET driver for BLDC applications
- 분량: 69쪽
- 확인 범위: 사용자가 제공한 PDF 사본 69쪽 전체의 텍스트. 블록도·패키지 도면·타이밍 그림은 텍스트로 읽히지 않아 확인하지 못했고, 표 일부(LIN 동특성, BDRV 세부 전기 특성, ESD 시험)는 수치를 옮기지 않았습니다.
- infineon.com의 동일 문서와는 대조하지 못했습니다. 제품 페이지의 문서 목록에는 이 데이터시트의 공개판이 버전 01_10(표시일 2026-08-10)으로 올라 있어, 이 노트의 Rev. 1.00과 다른 판입니다. 이 때문에 근거 수준을 Supported로 둡니다.
## 품번과 구성
| 품번 | 온도 등급 | Flash/RAM | 주파수 | 브리지 드라이버 |
|---|---|---|---|---|
| TLE9944EQA40 | Grade 1 | 72 KB / 6 KB | 40 MHz | 2상 |
| TLE9944EQW40 | Grade 0 | 72 KB / 6 KB | 40 MHz | 2상 |
| TLE9954EQA40 | Grade 1 | 72 KB / 6 KB | 40 MHz | 3상 |
| TLE9954EQW40 | Grade 0 | 72 KB / 6 KB | 40 MHz | 3상 |
- 패키지는 모두 TSDSO-32(도면 표기 PG-TSDSO-32-1)입니다.
- 이 문서의 품번 표에는 Flash 72 KB 제품만 있습니다. 48 KB 제품은 이 문서에 나오지 않습니다. [[TLE994x 5x Getting Started]]는 48 KB 변형도 언급하므로, 해당 변형의 데이터시트는 따로 확인해야 합니다.
- 온도: Grade 0은 Tj -40~175 °C, Grade 1은 Tj -40~150 °C입니다. AEC-Q100 Grade 0/1 기준으로 검증되었다고 표지에 적혀 있습니다.
## 핵심 사양 (원문 기준)
- 코어: 32비트 Arm® Cortex®-M23, 최대 40 MHz. 곱셈 1사이클, 나눗셈 17사이클.
- 메모리: Flash 최대 72 KB(EEPROM 에뮬레이션 포함), SRAM 최대 6 KB, BootROM(시작 절차, BSL, Flash 유틸리티 API).
- 전원: 단일 전원 VS 5.5~29 V.
- 안전: ISO 26262 SEooC, ASIL-B까지의 안전 요구.
- 보안: Arm® TrustZone®(소프트웨어 격리). 사이버보안 요구사항은 이 제품에 구현되어 있지 않습니다(아래 보안 절 참고).
- 통신: LIN 트랜시버(LINTRX, safe transmit off)와 LINUART, SSC(SPI 호환).
- 모터 제어: 2상/3상 브리지 드라이버(BDRV, 차지 펌프 포함), PWM용 CCU7, 로우사이드 션트 전류 센스 앰프(CSA).
- 아날로그: 12비트 ADC12, 최대 16개 입력, 전압 범위 3종.
- 타이머: 16비트 타이머 10개(GPT12 5개 + CCU7 5개), 24비트 SYSTICK 1개.
- 입출력: GPIO 5개(RESET, SWD 포함)와 GPI 3개(아날로그·디지털).
- 용도: 펌프, 팬 등 열관리 계통의 보조 구동 모터 제어.
## 핀 요약 (32핀 + 노출 패드)
- 2상(TLE994x)은 9, 10, 13번 핀이 NC이고, 3상(TLE995x)은 같은 핀이 SH3, GH3, GL3입니다.
- 공통 핀: VCPH, CP2N, CP1N, VSCP(차지 펌프), SH1·GH1·SH2·GH2·GL1·GL2(브리지), SL(로우사이드 소스), CSIP·CSIN(전류 센스), PB4~PB0, TMS/SWDIO, PI5~PI7, GND, VDDP, VDDSNS, GNDLIN, LIN, MON, VS.
- PB1/RST는 포트 1 겸 리셋, PB0/SWDCLK는 포트 0 겸 부트래치 및 SWD 클럭, TMS/SWDIO는 부트래치 및 SWD I/O입니다.
- PI5~PI7은 입력 전용(아날로그·디지털)이고, VDDSNS는 보호된 5 V 출력입니다. 노출 패드는 GND에 연결합니다.
## 한계값과 동작 범위
| 항목 | 값 | 비고 |
|---|---|---|
| VS 절대 최대 | -0.3~40 V | ISO 16750-2 억제된 부하 덤프 |
| VSCP 절대 최대 | -0.3~48 V | |
| VDDP, VDDSNS 절대 최대 | -0.3~5.5 V | |
| MON, LIN 절대 최대 | MON -0.3~40 V, LIN -40~40 V | |
| GHx, SHx, GLx, SL | -8~48 V | GHx-SHx, GLx-SL은 -0.3~14 V |
| VS 동작 범위 | 5.5~29 V | Tj > 150 °C에서 느린 램프로 올리면 VS 5.5~7 V 구간에서 기동할 수 있다는 각주가 있음 |
| VS 확장 범위 | 29~35 V (400 ms 이하) | 파라미터 편차 허용 |
| VS 저전압 확장 | 3.6~5.5 V | GPIO, CSA, ADC12, MON, BDRV, LINTRX에 편차 발생 |
| VSCP 동작 범위 | 8~29 V | 확장: 29~32 V (400 ms 미만), 7~8 V |
## 전류 소비와 열 저항
| 항목 | typ | max | 조건 |
|---|---|---|---|
| Active, 40 MHz | 25 mA | 30 mA | 타이머·통신·ADC·CSA 동작, 3상 PWM 20 kHz |
| Active, 20 MHz | – | 18 mA | |
| Active, LIN 수신 전용 | – | 15 mA | CPU IDLE, 주변장치 비활성 |
| Sleep | 20 µA | 35 µA | VS 7.3~18 V, Tj -40~85 °C |
| Stop | 60 µA | 80 µA | VS 7.3~18 V, Tj -40~85 °C |
| VSCP 동작 / 차단 | 35 mA (max 60 mA) / 3 µA 이하 | | BDRV 동작 / 정지 |
- 열 저항(TSDSO-32, JEDEC 2s2p): RthJC 5 K/W, RthJA 32 K/W, ΨJT 4 K/W.
## 블록별 요약
- **PMU:** VDDP 레귤레이터(5.0 V, 4.9~5.1 V, 최대 45 mA, 전류 제한 90~250 mA), VDDSNS 로드 스위치(최대 30 mA), 내부용 VDDC와 NVM용 VDD1V5NVM. VDDP 저전압 폴링 임계 3.1 V(typ), 저전압 경고 4.5 V, 과전압 상승 5.9 V. 상태 전이 시간: 전원 인가에서 첫 명령 실행까지 5 ms 이하, Active에서 Stop/Sleep까지 250 µs 이하, Stop에서 Active까지 300 µs 이하, Sleep에서 Active까지 5 ms 이하. 리셋 출력 low 100 µs(typ), 리셋 입력 low 폭은 150 µs 이상. PMU 과온 보호 185 °C(typ, 175~195 °C).
- **SCU:** 80 MHz, 20 MHz, 100 kHz 발진기. SYS0CLK은 1.9~40.6 MHz(typ 40 MHz). 필터 클럭은 2 MHz이고 사용자 설정으로 보장해야 합니다. REFCLK 이상 검출 11~17 µs, 마스터 클럭 상실에서 리셋까지 25~35 µs.
- **FSU:** 브리지 드라이버를 안전한 off 상태로 만들고 LIN 트랜시버 출력단을 끕니다. 입력 신호로 PMU_FAIL, BISTFAIL, CSAOC가 블록도에 표기되어 있습니다.
- **MCU:** TrustZone for Armv8-M(SAU 4개, 비보안 보호 영역 4개, 보안 보호 영역 4개), MPU, 메모리 접근 보호, 내장 오류 정정. DAP는 SWD로 접근하며 Halt after reset, 하드웨어 브레이크포인트 4개, 데이터 워치포인트 2개를 제공합니다. IP 보호를 위해 DAP를 끌 수 있습니다. NVIC는 외부 인터럽트 입력 32개를 갖습니다. CRC 엔진과 SYSTICK이 있습니다.
- **Flash 특성:** 페이지 쓰기 3 ms(typ, max 3.5 ms), 소거 약 4~4.5 ms(원문 표의 열 배치가 일반적이지 않아 min/typ/max 구분은 원문 확인 필요). 쓰기·소거 횟수는 UBSL/UCODE 세그먼트 1,000회, UDATA/EEPROM 세그먼트 30,000회. 데이터 보존은 일반 내구 세그먼트 최소 20년(typ 50년), 고내구 세그먼트 최소 5년.
- **MON:** 3 V(typ) 임계의 고전압 입력. 에지 기울기, 풀업·풀다운, 웨이크업을 설정할 수 있습니다.
- **DTS:** 다이 온도에 비례하는 전압을 냅니다.
- **GPIO:** 푸시풀, 오픈 드레인, 트라이스테이트. 출력 세기와 슬루율을 설정할 수 있고 풀업·풀다운을 선택할 수 있습니다.
- **LINTRX:** ISO 17987과 SAE J2602 준수, LIN 1.3~2.2 하위 호환. 동작 모드는 Normal, Receive-only, Wake-capable, Off입니다. 슬로프는 Normal 20 kBit/s, Fast 62.5 kBit/s, Flash mode 115 kBit/s입니다. 과온, 저전압, 과전류, TXD 타임아웃 보호가 있습니다.
- **LINUART:** 소수 분주 보레이트 생성기, 충돌 검출과 루프 지연 측정, LIN 헤더 생성과 BREAK/SYNC/PID 검출, 자동 보레이트 보정.
- **SSC:** 커맨더/리스폰더 모드, 전이중·반이중, 2~64비트, 보레이트 최대 20 MBaud(커맨더), 10 MBaud(리스폰더), 커맨더 칩 셀렉트 1~4개.
- **GPT12:** 16비트 타이머 5개. GPT1은 타이머 3개(최대 해상도 모듈 클럭/4, 증분 인터페이스 모드 포함), GPT2는 타이머 2개(모듈 클럭/2).
- **CCU7:** T12(채널 3개, 대칭·비대칭 PWM, 데드타임 제어), T13~T16. 멀티채널 모드(블록 정류), 홀 센서 패턴 검출, 외부 신호를 통한 CPU 부하 없는 비상 정지.
- **CSA:** 로우사이드 션트용. 단방향/양방향(출력 오프셋 typ 0.5 V, 2 V), 이득 11.34, 14.65, 20.65, 25.1, 35.1, 50.1, 공통 모드 입력 범위 -2~2 V, 션트 과전류 임계·필터 시간을 설정할 수 있습니다.
- **ADC12:** 12비트, 변환 시간 typ 850 ns, 정확도 typ 0.3 %. 입력 범위는 고전압 0~29 V, 중전압 0~4 V 또는 5 V, 저전압 0~2.44 V. 커널 클럭 20~50 MHz, HV 입력 샘플 시간 200 ns 이상. 시퀀서 4개, 디지털 비교기 4개, 1차 IIR 필터 4개. 정확도는 입력 범위에 따라 ±16, ±20, ±30 LSB12입니다.
- **BDRV:** 플로팅 게이트 드라이버, 전류 구동 출력단과 게이트 전류 프로파일, ON/OFF 지연과 기울기 측정, 활성 MOSFET 자동 검출, 교차 도통 방지 시간 설정, 슛스루 보호, 안전 차단 경로, 비활성 시 패시브 풀다운, 2단 차지 펌프, 단락·개방 부하·과온 검출.
## 보안 관련 문구
- 이 제품은 사이버보안 요구사항을 구현하지 않으므로 ISO 21434 준수 개발을 주장할 수 없다고 원문 7장에 적혀 있습니다.
- 다만 ISO 21434에 따른 TARA를 수행했고, 거기서 나온 사이버보안 클레임은 이 제품을 보안이 관련된 환경에 쓰는 고객이 반드시 구현해야 한다고 합니다. 클레임은 Datasheet Addendum(Z8F80819882)에 있다고 적혀 있으며, 이 지식창고에서는 [[TLE994x TLE995x Datasheet Addendum]]에 정리했습니다.
## 응용 회로 메모 (원문 19장 BOM 예시)
- VS 디커플링 최소 100 nF(X7R)와 버퍼 22 µF 초과, VDDP 디커플링 최소 100 nF와 버퍼 4.7 µF 예시, VDDSNS 디커플링 최소 100 nF와 버퍼 1 µF 예시.
- TMS/SWDIO 핀에 풀다운 저항 예시값 4.7 kΩ(RTMS)을 둡니다. [[TLE994x 5x Getting Started]]의 XMC-Link 관련 주의와 같은 값입니다.
- 차지 펌프 플라잉 커패시터 220 nF 2개, 저장 커패시터 470 nF, VSCP 필터 1 µF와 2 Ω 예시.
- 이 값들은 원문이 "application dependent" 또는 "e.g."로 표기한 예시이며 설계 확정값이 아닙니다.
## 개발 적용 시 확인할 점
아래는 이 문서를 읽고 제안하는 검토 항목이며, 보드 시험 결과가 아닙니다.
- 인터럽트 수: 표지는 "27 interrupts", 7장 MCU 기능은 "32 external interrupt inputs"입니다. 두 표현의 기준이 다른지 원문 인터럽트 표로 확인해야 합니다.
- 제품 페이지에는 동작 온도 -40~170 °C와 온도 범위 -40~175 °C가 함께 표기되어 있습니다. 이 노트는 데이터시트의 Grade별 Tj만 사용합니다.
- 2상(TLE994x)과 3상(TLE995x)은 BDRV 핀 구성이 다르므로 펌웨어의 3번째 하프 브리지 설정을 품번별로 분리해야 합니다.
- Rev. 1.00 이후 공개판 01_10이 올라와 있으므로 설계에 쓰기 전에 최신판과 개정 이력을 대조합니다.
- 이 문서만으로 User Manual, Firmware Reference Manual, Errata 내용을 대신할 수 없습니다. 레지스터 수준 설정은 해당 문서로 확인합니다.
## 날짜 확인 필요
- 표지 날짜와 개정 이력 날짜는 2025-07-07로 같고, PDF 메타데이터 생성일(2025-07-07)도 같습니다.
- 제품 페이지 문서 목록의 데이터시트 표시일은 2026-08-10(버전 01_10)이며 이 노트의 판과 다릅니다.
[[Infineon Collection]] · [[MCU Driver Develop Hub]] · [[TLE994x TLE995x Datasheet Addendum]] · [[TLE994x 5x Getting Started]]
