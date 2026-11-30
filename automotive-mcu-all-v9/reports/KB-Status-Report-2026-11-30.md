# 자동차 SW 개발 Knowledge Base 현황 보고서

- 기준일: 2026-11-30
- 패키지: automotive-mcu-all-v9.zip (저장소 `AI_Storage`의 `automotive-mcu/` 기준)
- 작성 근거: 이번 패키지에 포함된 노트, `source-registry.yaml`, `evidence-gaps.md`, `validate_kb.py` v2 실행 결과(이번에 직접 실행)
- 표기: "보고서 기재"는 원문에 있는 내용, "해석"과 "제안"은 이 보고서의 판단입니다.
- 취급 주의: 사내 FMA 보고서 요약(ECWF 8건)이 들어 있습니다. 이 보고서는 `automotive-mcu/` 밖의 `reports/`에 두었으니 공개 저장소에 올리지 마세요.

## 0. 요약

| 항목 | 값 |
|---|---|
| 지식 노트(검증기 집계) | 47건 = 콘텐츠 34 + Hub 10 + Overview 2 + HOME 1 |
| 카테고리별 콘텐츠 노트 | MCU Driver Develop 18, A-SPICE 6, SW 이슈(ECWF) 8, ETC 2 |
| 출처(registry) | 30건 (Infineon 13, ECWF 8, A-SPICE 5, ST 2, NXP 1, ALLDATASHEET 1) |
| 검증 | ERROR 0, WARN 7, 검증기 단위 테스트 10건 통과 |
| 원문 보관 | 30건 중 0건 (SHA-256 기록 0건). NXP-001 1건만 저장소 밖에 별도 다운로드 |
| 알려진 근거 공백 | 25건 (높음 12, 중간 10, 낮음 3) |

핵심 판단은 다음과 같습니다.

1. 구조와 형식은 갖춰졌습니다. 4개 카테고리, Hub 10개, 자동 검증, 출처 registry가 있고 깨진 링크는 0건입니다.
2. 내용의 근거는 아직 얕습니다. 출처 30건 중 문서 전체를 직접 읽은 것은 사용자 제공 사본 6건(Infineon 3, ST 2, intacs 1)이고, 사내 이슈 8건은 모두 Reported입니다. 원문은 한 건도 저장소에 보관되지 않았습니다.
3. 공개 저장소에 둘 수 있는지 미확인인 자료가 있습니다. 사내 보고서 8건, intacs 교육자료, restricted·Confidential 표기가 있는 Infineon 문서 2건입니다. 노트 34건이 모두 `confidentiality: public`입니다.
4. 영역 사이 연결이 약합니다. 콘텐츠 노트 간 카테고리 교차 링크는 MCU→ETC 2건뿐이고, ECWF 이슈 노트와 MCU·A-SPICE 노트 사이 링크는 없습니다.

## 1. 현재 지식 창고의 유형

### 1.1 카테고리 구성

| 번호 | 카테고리 | 폴더 | 다루는 내용 | 콘텐츠 노트 | Hub |
|---|---|---|---|---|---|
| 1 | MCU Driver Develop | `content/01-MCU-Driver-Develop/` | Infineon TLE9877/9879·TLE994x/995x, NXP S32K3, ST SPC5 FCCU 데이터시트·Errata·응용노트 요약, 제품 비교 | 18 | MCU Driver Develop Hub, Infineon Collection |
| 2 | A-SPICE | `content/02-A-SPICE/` | intacs Provisional Assessor 교육자료 기반 평가 개념·실무·프로세스별 권고 | 6 | A-SPICE Hub |
| 3 | 자동차 SW 개발 이슈 | `content/03-Automotive-SW-Issues/ECWF/` | 사내 FMA 이슈 보고서 요약. 프로젝트별 하위 폴더 규칙(현재 ECWF) | 8 | Automotive SW Issues Hub, ECWF Hub |
| 4 | ETC | `content/04-ETC/` | 보조 검색처(ALLDATASHEET), 용어집 | 2 | ETC Hub |
| - | 별도 분리 | `overview/` | Overview, TLE9877 Overview | 2 | - |

Hub는 모두 10개입니다. 공통 Hub 4개(Topic, Organization, Country, Timeline)와 카테고리 Hub 6개(MCU Driver Develop, Infineon Collection, A-SPICE, Automotive SW Issues, ECWF, ETC)입니다.

### 1.2 노트 유형(type)

| type | 건수 | 설명 |
|---|---|---|
| reference | 18 | 출처 한 건의 요약(데이터시트, 제품 페이지, 포털, 이슈 보고서 제외) |
| issue | 8 | SW 이슈 보고서 한 건 |
| concept | 3 | 개념 설명 |
| comparison | 2 | 두 출처의 비교 |
| process | 2 | 절차·실무 |
| glossary | 1 | 용어집 |

콘텐츠 노트 34건 기준입니다. `taxonomy.yaml`은 overview, technology, policy, regulation, standard, organization, company, project, country, research, dataset, hub 등 18종을 허용하지만 아직 쓰이지 않는 유형이 많습니다.

### 1.3 근거수준(evidence_level) 체계

순서는 README의 규칙(Confirmed > Supported > Reported > Inferred > Unverified)이고, 의미 설명은 이 KB의 노트 사용 방식에서 정리한 것입니다.

| 수준 | 의미 | 콘텐츠 노트 수 |
|---|---|---|
| Confirmed | 공식 출처가 있고 확인함 | 8 |
| Supported | 근거 문서를 읽고 요약함 | 13 |
| Reported | 보고·전언 수준(사내 보고서, 비공식 검색처) | 8 |
| Inferred | 추정 | 1 |
| Unverified | 미확인(소개 페이지만 확인, 보고서 미작성) | 4 |

"Confirmed"는 공식 웹 페이지나 PDF 표지를 확인했다는 뜻이고, 문서 본문 전체를 대조했다는 뜻이 아닙니다. 이 구분은 5절의 공백 목록에 반영돼 있습니다.

### 1.4 노트 작성 규칙

- 필수 frontmatter: title, type, status, evidence_level. 추가로 category, confidentiality(`public`만 허용), source_ids, last_verified를 씁니다.
- SW 이슈 노트: applies_to, issue_status(open·workaround·resolved·wontfix), reproduced를 씁니다. 본문 섹션은 한눈에 보기, 증상, 원인, 해결·우회, 재현·검증, 근거, 관련 문서입니다.
- A-SPICE 노트: aspice_version(3.1 또는 4.0), process_ids를 씁니다. `## 근거`와 `## 검증 상태` 섹션이 필수입니다.
- 출처 정책: 공개 저장소에는 공식 URL 링크와 요약만 둡니다(`source_policy: link-only`). 원문 PDF와 SHA-256은 비공개 dev 저장소(`automotive-mcu-development-knowledge-base-dev`)에 둡니다.
- 사내 정보: 고객사명, 공장·연구소명, 담당자 이름, 납품 수량은 노트에 옮기지 않습니다.

### 1.5 자동 검증 체계

- `scripts/validate_kb.py` v2: 오류 규칙 24종(E), 경고 규칙 11종(W). 규칙은 코드의 규칙 번호 기준으로 셌습니다.
- `scripts/test_validate_kb.py`: 단위 테스트 10건.
- `.github/workflows/validate-automotive-mcu.yml`: PR과 main push에서 검증, 매주 월요일 URL 도달성 점검.
- `schemas/document.schema.yaml`, `taxonomy/taxonomy.yaml`: 메타데이터 형식과 허용값.
- 이번에 확인된 한계: 검증기가 taxonomy의 `source_type` 값을 검사하지 못합니다(5절 24번).

## 2. 현재 창고 상황

### 2.1 카테고리별 근거수준

![카테고리별 근거수준](chart_category_evidence.png)

### 2.2 카테고리별 현황

| 카테고리 | 노트 | 본문 글자 수 | 현황 |
|---|---|---|---|
| MCU Driver Develop | 18 | 35,275 | Infineon 제품·포털과 NXP 노트는 웹 본문·PDF 표지·일부 확인 수준(Confirmed 8, Unverified 3). TLE994x/995x 3건과 ST FCCU 3건은 사용자 제공 PDF 전문을 읽었으나 공식 사이트 판과 대조하지 못했습니다(Supported 7). |
| A-SPICE | 6 | 25,376 | 교육자료(226쪽 이미지형 PDF)를 OCR로 읽고 6건으로 정리했습니다. 모두 Supported. PAM 원문(ASPICE-002~004)은 열람하지 못했고, 자료가 v3.0/3.x라 `aspice_version: "3.1"`은 추정입니다. |
| SW 이슈(ECWF) | 8 | 14,948 | PPTX 9개를 읽고 8건으로 정리했습니다. Reported 7, Unverified 1(563). `reproduced: false` 8건. |
| ETC | 2 | 1,641 | ALLDATASHEET(Reported), Glossary(Inferred, 출처 없음). |

### 2.3 출처(registry) 상태

![출처 근거수준과 원문 보관](chart_registry.png)

- 출처 30건 중 공식(`official: true`) 20건, 비공식 10건(ECWF 8, ASPICE-005, ALLDATASHEET).
- 근거수준: Reported 13, Confirmed 8, Supported 6, Unverified 3.
- 원문 보관: `not_downloaded` 29건, `downloaded_separately_not_in_repository` 1건(NXP-001). SHA-256이 기록된 항목은 0건입니다.
- ASPICE-001~004(VDA QMC 배포처 후보 4건)는 어떤 노트의 `source_ids`에도 들어 있지 않습니다.
- ECWF-001~008의 URL은 `https://internal.invalid/...` 자리표시자입니다.

출처를 읽은 범위는 다음과 같습니다.

| 읽은 범위 | 출처 |
|---|---|
| 사용자 제공 파일 전문(텍스트 PDF) | IFX-011, IFX-012, IFX-013, ST-001, ST-002 |
| 사용자 제공 파일 전문(OCR) | ASPICE-005 (226쪽, 표·그림 불완전) |
| 사용자 제공 PPTX(텍스트·표, 이미지 일부 OCR) | ECWF-001~008 |
| 웹 본문·PDF 표지·일부 확인 | IFX-001~006, IFX-010, NXP-001 |
| 소개 페이지만 확인(로그인 필요) | IFX-007, IFX-008, IFX-009 |
| 검색 결과로만 확인, 원문 미열람 | ASPICE-001~004 |
| 포털 홈 확인 | ADS-001 |

### 2.4 ECWF 이슈 현황

![ECWF 현상 유형과 상태](chart_ecwf.png)

| 이슈 | 현상 | issue_status | 보고서 상태 |
|---|---|---|---|
| ECWFME1-562 | Return PP 중 오버런, `WIPE_STOP_OUT`으로 천이해 OUT 방향 구동 | resolved | 튜닝 완료로 기재. 개선 후 검증 결과 없음 |
| ECWFME1-563 | 적설 내구시험 중 정지 | open (draft) | 보고서 미작성, 제목만 있음 |
| ECWFME1-568 | WET 환경 반전 시 타격 소음 | wontfix | Arm/Blade 유격 추정, SW 변경 없음 |
| ECWFME1-571 | Semi Wet 환경 Return PP 시 간헐적 충격·떨림 | open | 조건부 PASS, 추후 개선 검토 |
| ECWFME1 Issue 120-00 | 시험차량 브러쉬 탄화에 의한 정지 | open | 원인·대책·상태 칸 비어 있음 |
| ECW Total TP | 미사용 핀 Pull-Down·GND 처리 누락 (Front TLE9877 4건, Rear TLE9877 6건, Rear TLE9853 1건) | open | Front SW 개선만 AS-IS/TO-BE 제시 |
| ECW Total 내구 | 100만 Cycle 후 모터 Stuck | open | I Gain 영역 Duty 보상 부족 가설, 개선안 있음, 검증 없음 |
| ECWFGN7-21372 | PP 복귀 중 Stall 또는 외력 이동 시 0A~5A 전류 지속 출력 | open | 개선안 2가지, 2안은 코드 주석상 검토 중 |

8건 모두 재현 절차와 공식 근거가 없습니다(`reproduced: false`). 개선안이 있는 건(562, TP, 내구, GN7)에는 개선 후 검증 결과가 없습니다.

### 2.5 구축 이력

| 버전 | 내용 | 지식 노트 수 |
|---|---|---|
| 최초 검토 | 저장소 구조 파악, 22개 노트 수동 검증, 문제점 보고 | 22 |
| v2 | 폴더 재구성(01~04), 자동 검증기와 CI, 폴더명 MCU Driver Develop | 26 |
| v3, v5 | ST FCCU 노트 3건, Hub 복구, ST URL 변경 | 29 |
| v6 | Infineon TLE994x/995x 3건 | 32 |
| v7 | A-SPICE 6건 (교육자료) | 38 |
| v8 | ECWF 5건 | 44 |
| v9 (이번) | ECWF 3건, 공백 목록 확장, 이 보고서 | 47 |


### 2.6 검증 결과 (이번 패키지에서 직접 실행)

- `python scripts/validate_kb.py .` : 노트 47건, registry 30건, ERROR 0, WARN 7.
- `python -m unittest discover -s scripts` : 10건 통과.
- WARN 7건은 모두 W20("Confirmed이지만 원문이 보관되지 않았습니다")이며 IFX-001, 002, 003, 004, 005, 006, 010입니다. 원문을 dev 저장소에 보관하고 SHA-256을 기록하면 해소됩니다.
- `--check-urls`(URL 도달성)는 네트워크가 없어 실행하지 않았습니다.
- wikilink 209개(마크다운 파일별 고유 링크 합) 중 깨진 링크 0건. 어떤 Hub·노트에서도 링크되지 않은 파일은 README와 템플릿 2개뿐입니다.

## 3. ECWF 이슈 분석: 유형, 공통 원인, 재발 방지

노트 8건을 근거로 합니다. 원인이 확정된 건은 없고, 보고서에 "재발 방지" 항목이 따로 있는 건도 없습니다.

### 3.1 현상 유형

| 유형 | 이슈 | 보고서의 원인 서술 |
|---|---|---|
| A. PP 복귀·정지 제어 | 562, 571, GN7-21372 | 562: Position KP·Speed KI가 크고 DECRATIO가 작은 설정에서 발생. 571: PP 부근 물기로 미끄러진 것으로 추정. GN7: PP 도달 후 출력 차단과 이탈 시 복귀 재시도가 반복됨 |
| B. 정지(Stall/Stuck) | ECW Total 내구, 120-00, 563 | 내구: 정지 마찰력 증가에 I Gain 영역 Duty 보상 부족(가설). 120-00: 브러쉬 열 누적에서 Stall 감지 정지까지의 가설 경로. 563: 내용 없음 |
| C. Wet 환경 소음 | 568 | Arm/Blade 유격 추정. 571도 Wet 계열이라 같은 방향으로 종결 |
| D. 설정 누락 | ECW Total TP | 전수 조사 표가 근거. 원인 문장 없음. 일부는 "양산 시 Input 설정 누락"으로 기재 |

571은 Wet 환경 현상이지만 제어 구간이 PP 복귀라서 A에 두었습니다.

### 3.2 공통 원인 (해석)

- **A:** 조건 기반 상태 천이가 오버런과 외력 같은 정상 범위 밖의 상황에 약합니다. 562는 각도 임계값 초과만으로 `WIPE_STOP_OUT`으로 넘어갔고, GN7은 복귀 시도를 제한하는 로직이 없습니다. 562와 GN7은 `WIPE_STOP_PP` 계열 상태를 함께 다루지만 두 보고서가 서로의 연관을 언급하지는 않습니다. 562는 KP, KI, DECRATIO 세 값이 동시에 달라서 어느 값이 원인인지 분리되지 않았습니다.
- **B:** 시간이 지나 부하나 저항이 변해도 Duty 보상과 Stall 감지 기준은 그대로입니다. 120-00은 Stall 카운터가 두 Lot 모두 254회 이상(FULL)으로 포화되어 차이를 알 수 없고, 11월 Lot의 전류 진폭이 4월 Lot의 약 2.9배(Low)와 2.3배(High)지만 Lot와 SW 버전(A.03→1.00)이 동시에 달라 어느 쪽 영향인지 분리되지 않습니다.
- **C:** 원인이 기구 쪽으로 추정되어 SW 튜닝만으로 해소되지 않았고, 두 건 모두 확인 시험이 보고서에 없습니다.
- **D:** 핀을 하나씩 확인하는 방식이라 MCU 3종 모두에서 누락이 나왔습니다. 누락이 어떤 불편을 일으켰는지는 보고서에 없습니다.

### 3.3 재발 방지 항목

| # | 항목 | 대상 | 구분 |
|---|---|---|---|
| 1 | PP 복귀 재시도에 횟수 제한(3회)을 둔다 | GN7 | 보고서 개선안 |
| 2 | IPP 복귀 중 Stall이면 `WIPE_STOP_IPP`로 천이한다 (코드 주석상 확정 여부 불분명) | GN7 | 보고서 개선안 |
| 3 | 오버런 방지 신규 로직과 동특성을 만족하는 튜닝 (적용 여부 미기재) | 562 | 보고서 개선 계획 |
| 4 | SNOW_Block 구간을 1초 이상 벗어나지 못하면 Full Duty의 15%를 더하고 최대 45%까지 올린다 | 내구 Stuck | 보고서 개선안 |
| 5 | Front TLE9877 미사용 핀을 포트 레지스터로 설정한다 (TO-BE 값 일부 미판독) | TP | 보고서 개선안 |
| 6 | Return PP 파라미터를 하나씩 바꿔 기여도를 분리한다 | 562 | 제안 |
| 7 | 각 상태의 반대 방향 구동과 오버런·외력 시 천이를 점검하는 항목을 만든다 | 562, GN7 | 제안 |
| 8 | 복귀·재시도 로직마다 횟수·시간 제한이 있는지 체크리스트로 확인한다 | GN7 | 제안 |
| 9 | 내구 후 기동 토크 여유와 추가 Duty가 발열·전류에 주는 영향까지 재시험한다 | 내구 Stuck, 120-00 | 제안 |
| 10 | Stall 카운터가 포화되지 않게 폭을 늘리거나 포화를 별도 기록한다 | 120-00 | 제안 |
| 11 | 모터 Lot와 SW 버전을 동시에 바꾸지 않거나 따로 비교한다 | 120-00 | 제안 |
| 12 | Wet·Semi Wet 조건을 시험 항목에 넣고 추정 원인(물기, 유격)을 확인한다 | 568, 571 | 제안 |
| 13 | 양산 SW 초기화에서 미사용 핀 방향과 풀 설정을 점검하고 신규 MCU 적용 시 전수 조사를 반복한다 | TP | 제안 |
| 14 | 보고서 필수 항목에 SW 버전, Lot, 재현 조건, 개선 후 검증 결과를 넣는다 | 전체 | 제안 |

14번의 근거는 8건이 모두 `reproduced: false`이고, 내구 Stuck 건의 SW 버전과 Lot가 "?"라는 점입니다.

## 4. 부족한 점

### 4.1 근거와 원문

1. 원문 보관 0건. 노트를 재검증할 수 없습니다(W20 7건). dev 저장소 scaffold는 준비돼 있지만 저장소 생성과 PDF 내려받기는 사용자 환경에서 해야 합니다.
2. ECWF 8건은 사내 보고서의 요약이라 재현·공식 근거가 없고, URL은 자리표시자이며 원본 PPTX도 보관되지 않았습니다.
3. A-SPICE 노트 6건은 PAM 원문과 대조하지 못했습니다. BP·GP 문구와 절 번호가 미검증이고, PAM 버전(3.1 여부)도 추정입니다.
4. 사용자 제공 사본 5건(Infineon 3, ST 2)은 공식 사이트의 동일 문서와 대조하지 못했습니다. TLE994x/995x는 공개판(01_10)이 사본(Rev. 1.00)보다 새롭습니다.
5. 이미지·표 판독 한계: A-SPICE 평가 범주별 독립성 요건 표와 프로세스 간 의존 표, GN7 코드 값, TP 포트 레지스터 값, 562 일부 파라미터가 OCR로 읽히지 않았습니다.

### 4.2 내용 범위

1. Infineon TLE9877 Overview의 UART 지원, "진단용" 8비트 ADC, 온도 범위 기준이 데이터시트와 대조되지 않았습니다.
2. TLE9879QXA40 정확한 품번 데이터시트와 로그인 필요 문서 3건(User Manual, FAQ, FOC 가이드)의 본문이 없습니다.
3. 개선안이 있는 ECWF 4건(562, TP, 내구, GN7)에는 개선 후 검증 결과가 없고, 563은 보고서가 비어 있습니다.
4. Rear MCU TLE9853에 대한 MCU 노트가 없습니다. ECWF TP 노트와 ECWF Hub에서만 언급됩니다.
5. Country Hub에 국가별 규정·표준 노트가 없고, Organization Hub의 수집 계획(LX61104, Keil, SEGGER)은 시작하지 않았습니다.
6. 이슈 유형별 공통 원인과 재발 방지 분석은 이 보고서에만 있고 KB 노트로는 반영되지 않았습니다.

### 4.3 구조와 품질

1. 카테고리 간 연결이 약합니다. ECWF 이슈 노트와 MCU(TLE9877, TLE9853)·A-SPICE(SWE, SUP 프로세스) 노트 사이 링크가 없습니다.
2. 콘텐츠 노트 중 Glossary는 출처가 없습니다(Inferred).
3. registry의 `source_type` 표기가 섞여 있습니다(ST-001, 002는 `application_note`, 나머지는 `application-note`). 검증기가 잡지 못합니다.
4. ST-001, ST-002의 URL이 같은 사이트 메인이라 AN5013과 AN5254를 URL로 구분할 수 없습니다.
5. IFX-004 날짜가 표지(2025-09-15), PDF 메타데이터(2025-10-02), 제품 페이지(2026-04-13)에서 서로 다릅니다.

### 4.4 정책과 권리

1. 콘텐츠 노트 34건이 모두 `confidentiality: public`입니다. 검증기와 schema가 public만 허용하기 때문에, 비공개로 둬야 하는 자료는 현재 구조에서는 표현할 수 없습니다.
2. intacs 교육자료는 복제·배포를 제한하는 취지의 문구가 있고, Infineon Addendum은 "restricted", Getting Started는 "Confidential" 표기가 있습니다. 노트는 재서술 요약이지만 공개 가능 여부는 확인하지 못했습니다.
3. 사내 보고서 8건의 공개 저장소 반영 가능 여부를 확인하지 못했습니다.

### 4.5 우선순위 높음 공백 12건

| # | 대상 | 공백 | 해결 방법 |
|---|---|---|---|
| 1 | TLE9877 Overview | UART 지원 근거 없음 (제품 페이지 Interfaces는 PWM, LIN) | 데이터시트 통신 인터페이스 장 확인 |
| 2 | TLE9877 Overview | "진단용" 8비트 ADC의 용도 근거 없음 | 데이터시트 ADC 장 확인 |
| 4 | Errata (IFX-006) | RAM 0x18000014 서술을 원문과 직접 대조하지 못함 | PDF 보관 후 4쪽 1.1절 대조 |
| 10 | A-SPICE (ASPICE-001~004) | 검색 결과로만 확인, 원문 미열람. 노트 6건은 교육자료(ASPICE-005) 기반이라 PAM 절 번호와 BP·GP 문구 미대조 | PAM PDF 확보 후 절 번호 단위 검증 |
| 11 | ECWF 이슈 노트 8건 (ECWF-001~008) | 사내 보고서 요약이며 재현·공식 근거 없음(Reported 이하). registry url은 자리표시자(.invalid). 원문 PPTX 미보관. 배포 조건(고객사·사내 정보) 확인 필요 | 실제 사내 경로로 url 교체, PPTX를 비공개 dev 저장소에 보관, 공개 저장소 반영 가능 여부 확인 |
| 12 | ASPICE-005 | 이미지형 PDF OCR로 읽음(표·그림 불완전), 공개 배포 여부와 배포 조건 미확인, v3.0/3.x 표기만 있어 PAM 3.1 여부 미확정 | intacs 배포 조건 확인, 표·그림 쪽 재확인 |
| 14 | ECWFME1-563 | 보고서 미작성 (제목만 있음) | 작성본 수령 후 노트 갱신 |
| 15 | ECWFME1 Issue 120-00 | 원인·대책·상태 미기재, 6쪽 가설별 판정 미확인, 고품 사진·전 차종 전류 데이터 칸 비어 있음 | 보고서 갱신본 수령 |
| 17 | ECW Total TP 미사용핀 (ECWF-006) | Pull Mode별 전압 값, TO-BE 포트 레지스터(PUDEN) 값, Rear MCU의 SW 개선, SH3·XTAL1 GND 처리 방법 미확인. 양산 SW 반영 여부 없음 | 원본 캡처 확인, Rear 개선 자료와 반영 이력 확보 |
| 18 | ECW Total 내구 Stuck (ECWF-007) | 원인은 가설뿐이며 측정 근거 없음. SW 버전·Lot 미기재, SNOW_Block 정의와 TO-BE 흐름도 없음, 개선 후 검증 없음 | 내구 로그, 정지 마찰력 측정, 개선 후 재시험 결과 확보 |
| 19 | ECWFGN7-21372 (ECWF-008) | PP·IPP·LRP 정의 없음, 개선 1·2의 AS-IS/TO-BE 구분이 도식 위치 판단, 코드 값·함수명 OCR 불확실, 개선 2는 코드 주석상 검토 중, 개선 후 검증 없음 | 코드 원본과 정의 확인, 개선 후 전류 측정 결과 확보 |
| 23 | 공개 정책 (confidentiality) | 콘텐츠 노트 34건 전부 `confidentiality: public`. 사내 보고서 8건, intacs 교육자료, restricted/Confidential 표기 Infineon 문서 2건의 요약 포함. 검증기와 schema는 public만 허용 | 공개 가능 여부 확인. 불가 시 비공개 저장소로 분리하고 검증 규칙 별도 적용 |

## 5. 개선 제안 (제안)

| 시기 | 항목 | 해소되는 공백 |
|---|---|---|
| 즉시 | 공개 저장소 반영 가능 여부 확인(사내 보고서, intacs, restricted·Confidential 문서). 불가 시 비공개 저장소로 분리 | 23, 11, 12 |
| 즉시 | ECWF-001~008 URL을 실제 사내 경로로 교체, 원본 PPTX를 비공개 dev 저장소에 보관 | 11 |
| 단기 | dev 저장소를 만들고 공개 PDF의 SHA-256을 기록해 W20 경고 7건 해소 | 1~8 |
| 단기 | PAM 원문(VDA QMC)을 받아 A-SPICE 노트의 BP·GP와 절 번호 대조, PAM 버전 확정 | 10, 12 |
| 단기 | 563 작성본, Issue 120 갱신본, 562·GN7 코드 원본과 개선 후 검증 결과 수령 | 13~19 |
| 단기 | ST AN5013, AN5254 개별 문서 주소 수령 후 registry 교체 | 25 |
| 중기 | ECWF 이슈 노트에서 MCU·A-SPICE 노트로 링크를 추가하고 유형별 패턴 노트 작성 | 21, 22 |
| 중기 | TLE9853 데이터시트 확보 후 MCU 노트 추가 | 20 |
| 중기 | 검증기에 taxonomy `source_type` 검사와 비공개 자료 분리 규칙 추가 | 24, 23 |

## 6. 이 패키지 사용 방법

1. zip을 풀어 `AI_Storage` 저장소 루트에 덮어씁니다. `automotive-mcu/` 아래가 최신 상태입니다.
2. 이전 구조의 파일이 남아 있다면 `bash MIGRATE.sh`를 실행합니다(`git rm --ignore-unmatch`라서 이미 지웠으면 영향이 없습니다).
3. `automotive-mcu/content/02-A-SPICE/.gitkeep`과 `content/03-Automotive-SW-Issues/.gitkeep`은 이 패키지에서 제거했습니다. 로컬에 남아 있으면 삭제하세요.
4. `automotive-mcu-dev-scaffold/`는 비공개 저장소의 루트에 복사합니다.
5. `reports/KB-Status-Report-2026-11-30.*`와 이미지는 공개 저장소에 올리지 마세요.
6. `python automotive-mcu/scripts/validate_kb.py automotive-mcu`로 검증합니다.

## 부록 A. 콘텐츠 노트 34건

| 카테고리 | 노트 | type | 근거수준 | status | last_verified | issue_status |
|---|---|---|---|---|---|---|
| MCU Driver Develop | AN5013 SPC584Cx SPC58ECx FCCU Fault Sources | reference | Supported | active | 2026-11-30 | - |
| MCU Driver Develop | AN5254 SPC58EHx SPC58NHx FCCU Fault Sources | reference | Supported | active | 2026-11-30 | - |
| MCU Driver Develop | Infineon Community | reference | Confirmed | active | 2026-10-28 | - |
| MCU Driver Develop | Infineon Digital Documentation | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | S32K3xx Datasheet | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | SPC58 FCCU AN5013 vs AN5254 | comparison | Supported | active | 2026-11-30 | - |
| MCU Driver Develop | TLE986x TLE987x Errata | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | TLE986x TLE987x FAQ | reference | Unverified | active | 2026-10-26 | - |
| MCU Driver Develop | TLE9877 vs TLE9879 | comparison | Supported | active | 2026-10-26 | - |
| MCU Driver Develop | TLE9877QXA40 Datasheet | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | TLE9877QXA40 Product | reference | Confirmed | active | 2026-11-30 | - |
| MCU Driver Develop | TLE9879-2QXA40 Datasheet | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | TLE9879QXA40 Product | reference | Confirmed | active | 2026-10-26 | - |
| MCU Driver Develop | TLE987x FOC Getting Started | reference | Unverified | active | 2026-10-26 | - |
| MCU Driver Develop | TLE987x User Manual | reference | Unverified | active | 2026-10-26 | - |
| MCU Driver Develop | TLE994x 5x Getting Started | reference | Supported | active | 2026-11-30 | - |
| MCU Driver Develop | TLE994x TLE995x Datasheet | reference | Supported | active | 2026-11-30 | - |
| MCU Driver Develop | TLE994x TLE995x Datasheet Addendum | reference | Supported | active | 2026-11-30 | - |
| A-SPICE | A-SPICE Assessment Process and Techniques | process | Supported | active | 2026-11-30 | - |
| A-SPICE | A-SPICE Capability Levels and Rating | concept | Supported | active | 2026-11-30 | - |
| A-SPICE | A-SPICE Engineering and Support Practice Notes | process | Supported | active | 2026-11-30 | - |
| A-SPICE | A-SPICE Generic Practices CL2 CL3 | concept | Supported | active | 2026-11-30 | - |
| A-SPICE | A-SPICE Process Interpretation Notes | concept | Supported | active | 2026-11-30 | - |
| A-SPICE | Provisional Assessor Training Material KAATA | reference | Supported | active | 2026-11-30 | - |
| SW 이슈 | ECW Total TP 미사용핀 Pull-Down 누락 | issue | Reported | active | 2026-11-30 | open |
| SW 이슈 | ECW Total 내구 평가 중 모터 Stuck | issue | Reported | active | 2026-11-30 | open |
| SW 이슈 | ECWFGN7-21372 PP 외력 이동 시 전류 지속 소비 | issue | Reported | active | 2026-11-30 | open |
| SW 이슈 | ECWFME1 Issue 120-00 시험차량 브러쉬 탄화 | issue | Reported | active | 2026-11-30 | open |
| SW 이슈 | ECWFME1-562 Under PP 현상 발생 | issue | Reported | active | 2026-11-30 | resolved |
| SW 이슈 | ECWFME1-563 적설 내구시험 중 정지 | issue | Unverified | draft | 2026-11-30 | open |
| SW 이슈 | ECWFME1-568 반전 시 타격 소음 | issue | Reported | active | 2026-11-30 | wontfix |
| SW 이슈 | ECWFME1-571 Return PP 간헐적 충격 및 떨림 | issue | Reported | active | 2026-11-30 | open |
| ETC | ALLDATASHEET | reference | Reported | active | 2026-10-26 | - |
| ETC | Glossary | glossary | Inferred | active | - | - |

## 부록 B. 출처 registry 30건

| ID | 제목 | 기관 | 근거수준 | 원문 보관 | 공식 |
|---|---|---|---|---|---|
| IFX-001 | Infineon Digital Documentation | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-002 | TLE9877QXA40 Product | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-003 | TLE9879QXA40 Product | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-004 | TLE9877QXA40 Datasheet | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-005 | TLE9879-2QXA40 Datasheet | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-006 | TLE986x TLE987x Errata | Infineon Technologies | Confirmed | not_downloaded | 예 |
| IFX-007 | TLE987x User Manual | Infineon Technologies | Unverified | not_downloaded | 예 |
| IFX-008 | TLE986x TLE987x FAQ | Infineon Technologies | Unverified | not_downloaded | 예 |
| IFX-009 | TLE987x FOC Getting Started | Infineon Technologies | Unverified | not_downloaded | 예 |
| IFX-010 | Infineon Developer Community Forums | Infineon Technologies | Confirmed | not_downloaded | 예 |
| ADS-001 | ALLDATASHEET Korea | ALLDATASHEET | Reported | not_downloaded | 아니오 |
| NXP-001 | S32K3xx Data Sheet | NXP Semiconductors | Confirmed | downloaded_separately_not_in_repository | 예 |
| ASPICE-001 | Automotive SPICE Publications (VDA QMC) | VDA QMC | Reported | not_downloaded | 예 |
| ASPICE-002 | Automotive SPICE PAM 3.1 | VDA QMC | Reported | not_downloaded | 예 |
| ASPICE-003 | Automotive SPICE PAM 4.0 | VDA QMC | Reported | not_downloaded | 예 |
| ASPICE-004 | Automotive SPICE PAM 4.1 Preview | VDA QMC | Reported | not_downloaded | 예 |
| ASPICE-005 | intacs certified Provisional Assessor Training Material (KAATA 제공본) | intacs (International Assessor Certification Scheme e.V.) | Supported | not_downloaded | 아니오 |
| ST-001 | AN5013 SPC584Cx/SPC58ECx FCCU fault sources and reaction | STMicroelectronics | Supported | not_downloaded | 예 |
| ST-002 | AN5254 SPC58EHx/SPC58NHx FCCU fault sources and reaction | STMicroelectronics | Supported | not_downloaded | 예 |
| IFX-011 | TLE994x/TLE995x Datasheet | Infineon Technologies | Supported | not_downloaded | 예 |
| IFX-012 | TLE994x/TLE995x Datasheet Addendum (cybersecurity) | Infineon Technologies | Supported | not_downloaded | 예 |
| IFX-013 | TLE994x/5x Getting Started Application Note | Infineon Technologies | Supported | not_downloaded | 예 |
| ECWF-001 | FMA_ECWFME1-562 - [SOP][SW 튜닝] Under PP 현상 발생 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-002 | FMA_ECWFME1-563 - [SOP][내구 시험] 적설 시험 중 정지 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-003 | FMA_ECWFME1-568 - [SOP27MY][실차 TEST] 반전 시 타격 소음 발생 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-004 | FMA_ECWFME1-571 - [SOP27MY][SW튜닝] Return PP 시 간헐적 충격 및 떨림 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-005 | FMA_ECWFME1_Issue_120-00 - 완성차 시험차량 브러쉬 탄화 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-006 | FMA_ECW_Total_TP(미사용핀)_PullDown누락 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-007 | FMA_ECW_Total_내구 평가중 모터 Stuck | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |
| ECWF-008 | FMA_ECWFGN7-21372_PP외력이동시전류지속소비 | DY AUTO (사내 FMA 이슈 보고서) | Reported | not_downloaded | 아니오 |

## 부록 C. 근거 공백 25건 전체

| # | 대상 | 공백 | 해결 방법 | 우선순위 |
|---|---|---|---|---|
| 1 | TLE9877 Overview | UART 지원 근거 없음 (제품 페이지 Interfaces는 PWM, LIN) | 데이터시트 통신 인터페이스 장 확인 | 높음 |
| 2 | TLE9877 Overview | "진단용" 8비트 ADC의 용도 근거 없음 | 데이터시트 ADC 장 확인 | 높음 |
| 3 | TLE9877 Overview | 온도 범위가 접합온도인지 주변온도인지 미확인 | 데이터시트 동작 범위 표 확인 | 중간 |
| 4 | Errata (IFX-006) | RAM 0x18000014 서술을 원문과 직접 대조하지 못함 | PDF 보관 후 4쪽 1.1절 대조 | 높음 |
| 5 | IFX-004 | 표지 2025-09-15, PDF 메타데이터 2025-10-02, 제품 페이지 2026-04-13이 서로 다름 | 개정 이력(Revision History) 표 확인 | 중간 |
| 6 | IFX-006 | IFX-004와 표지 날짜가 동일 | 표지 재확인 | 낮음 |
| 7 | TLE9879QXA40 | 정확한 품번 데이터시트 본문 미확보 (-2 데이터시트로 대체 불가) | 공식 PDF 확보 | 중간 |
| 8 | IFX-007/008/009 | 로그인 문서 소개만 확인 | 로그인 후 PDF 확보 및 리비전 기록 | 중간 |
| 9 | S32K3xx (NXP-001) | 표지·지원 품번 외 세부 사양 미검토 | 필요한 장 선정 후 대조 | 낮음 |
| 10 | A-SPICE (ASPICE-001~004) | 검색 결과로만 확인, 원문 미열람. 노트 6건은 교육자료(ASPICE-005) 기반이라 PAM 절 번호와 BP·GP 문구 미대조 | PAM PDF 확보 후 절 번호 단위 검증 | 높음 |
| 11 | ECWF 이슈 노트 8건 (ECWF-001~008) | 사내 보고서 요약이며 재현·공식 근거 없음(Reported 이하). registry url은 자리표시자(.invalid). 원문 PPTX 미보관. 배포 조건(고객사·사내 정보) 확인 필요 | 실제 사내 경로로 url 교체, PPTX를 비공개 dev 저장소에 보관, 공개 저장소 반영 가능 여부 확인 | 높음 |
| 12 | ASPICE-005 | 이미지형 PDF OCR로 읽음(표·그림 불완전), 공개 배포 여부와 배포 조건 미확인, v3.0/3.x 표기만 있어 PAM 3.1 여부 미확정 | intacs 배포 조건 확인, 표·그림 쪽 재확인 | 높음 |
| 13 | ECWFME1-562 | Return PP 파라미터 값 일부(positionKP, speedKI)가 코드 캡처 OCR로 판독되지 않음. 3쪽 표와 4쪽 코드의 이름이 달라 대응 미확인. 튜닝 후 검증 결과 없음 | 코드 캡처 원본 확인, 시험 결과 확보 | 중간 |
| 14 | ECWFME1-563 | 보고서 미작성 (제목만 있음) | 작성본 수령 후 노트 갱신 | 높음 |
| 15 | ECWFME1 Issue 120-00 | 원인·대책·상태 미기재, 6쪽 가설별 판정 미확인, 고품 사진·전 차종 전류 데이터 칸 비어 있음 | 보고서 갱신본 수령 | 높음 |
| 16 | ECWFME1-568, 571 | 작성일 없음. 568은 튜닝 결과 메일 원문 미열람, 571은 캡처 이미지 1장 미판독 | 메일·원본 이미지 확인 | 중간 |
| 17 | ECW Total TP 미사용핀 (ECWF-006) | Pull Mode별 전압 값, TO-BE 포트 레지스터(PUDEN) 값, Rear MCU의 SW 개선, SH3·XTAL1 GND 처리 방법 미확인. 양산 SW 반영 여부 없음 | 원본 캡처 확인, Rear 개선 자료와 반영 이력 확보 | 높음 |
| 18 | ECW Total 내구 Stuck (ECWF-007) | 원인은 가설뿐이며 측정 근거 없음. SW 버전·Lot 미기재, SNOW_Block 정의와 TO-BE 흐름도 없음, 개선 후 검증 없음 | 내구 로그, 정지 마찰력 측정, 개선 후 재시험 결과 확보 | 높음 |
| 19 | ECWFGN7-21372 (ECWF-008) | PP·IPP·LRP 정의 없음, 개선 1·2의 AS-IS/TO-BE 구분이 도식 위치 판단, 코드 값·함수명 OCR 불확실, 개선 2는 코드 주석상 검토 중, 개선 후 검증 없음 | 코드 원본과 정의 확인, 개선 후 전류 측정 결과 확보 | 높음 |
| 20 | MCU 노트 범위 (TLE9853) | ECWF-006이 다루는 Rear MCU TLE9853에 대한 MCU 노트가 없음 (TLE9853 언급은 ECWF 노트와 ECWF Hub뿐) | TLE9853 데이터시트 확보 후 `content/01-MCU-Driver-Develop/`에 노트 추가 | 중간 |
| 21 | 카테고리 간 연결 | 콘텐츠 노트 간 카테고리 교차 링크가 MCU→ETC 2건뿐. ECWF 이슈와 MCU·A-SPICE 노트 사이 링크 없음 | 이슈 노트 `related`에 해당 MCU 노트와 A-SPICE 프로세스 노트 연결 | 중간 |
| 22 | ECWF 유형별 분석 | 현상 유형 4종, 공통 원인, 재발 방지 항목을 대화에서 정리했으나 KB 노트로는 미반영 | 사용자 승인 후 패턴 노트 작성 (재발 방지 항목은 보고서 개선안과 제안을 구분) | 중간 |
| 23 | 공개 정책 (confidentiality) | 콘텐츠 노트 34건 전부 `confidentiality: public`. 사내 보고서 8건, intacs 교육자료, restricted/Confidential 표기 Infineon 문서 2건의 요약 포함. 검증기와 schema는 public만 허용 | 공개 가능 여부 확인. 불가 시 비공개 저장소로 분리하고 검증 규칙 별도 적용 | 높음 |
| 24 | registry source_type 표기 | taxonomy는 `application-note`인데 ST-001, ST-002는 `application_note`로 등록(IFX-008, IFX-009, IFX-013은 하이픈). 검증기는 이를 잡지 못함 | ST-001, ST-002를 `application-note`로 수정하고 검증기에 taxonomy 값 검사 추가 | 낮음 |
| 25 | ST-001, ST-002 URL | 두 항목 url이 사이트 메인(사용자 지정)으로 같아 AN5013과 AN5254를 URL로 구분할 수 없음. 사용자는 AN 원문 직접 연결을 선호 | AN5013, AN5254 개별 문서 주소 수령 후 registry 교체 | 중간 |

## 부록 D. 검증 WARN 7건

| 코드 | 출처 | 내용 |
|---|---|---|
| W20 | IFX-001 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-002 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-003 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-004 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-005 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-006 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
| W20 | IFX-010 | Confirmed이지만 원문이 보관되지 않았습니다(재검증 불가) |
