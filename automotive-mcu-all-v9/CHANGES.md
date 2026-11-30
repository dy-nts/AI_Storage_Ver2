# 변경 내역 (v9, 2026-11-30): ECWF 이슈 3건 추가와 현황 보고서

## 추가 (content/03-Automotive-SW-Issues/ECWF/, 3건)
- ECW Total TP 미사용핀 Pull-Down 누락
- ECW Total 내구 평가 중 모터 Stuck
- ECWFGN7-21372 PP 외력 이동 시 전류 지속 소비

## 수정
- data/source-registry.yaml: ECWF-006~008 추가 (url은 자리표시자)
- hubs/ECWF Hub, Automotive SW Issues Hub, Topic Hub, overview/Overview, README.md
- automotive-mcu-dev-scaffold/project/evidence-gaps.md: 17~19번 추가, 20~23번 추가(TLE9853 노트 없음, 카테고리 간 연결, ECWF 패턴 노트 미반영, 공개 정책), 번호 순 정렬

## 보고서 추가
- reports/KB-Status-Report-2026-11-30.md, .docx (지식 창고 유형, 현황, 부족한 점)

## 검증 (validate_kb.py v2, 이번 패키지에서 직접 실행)
노트 47건(콘텐츠 34 + Hub 10 + Overview 2 + HOME 1), registry 30건, ERROR 0, WARN 7(기존 W20과 동일), 단위 테스트 10건 통과

# 변경 내역 (v8, 2026-11-30): 자동차 SW 개발 이슈(ECWF) 추가

## 추가 (content/03-Automotive-SW-Issues/ECWF/, 5건)
- ECWFME1-562 Under PP 현상 발생
- ECWFME1-563 적설 내구시험 중 정지 (보고서 미작성, draft)
- ECWFME1-568 반전 시 타격 소음
- ECWFME1-571 Return PP 간헐적 충격 및 떨림
- ECWFME1 Issue 120-00 시험차량 브러쉬 탄화
- hubs/ECWF Hub.md

## 수정
- data/source-registry.yaml: ECWF-001~005 추가 (url은 자리표시자)
- hubs/Automotive SW Issues Hub, Topic Hub, overview/Overview, README.md
- automotive-mcu-dev-scaffold/project/evidence-gaps.md (11번 교체, 13~16번 추가)
- content/03-Automotive-SW-Issues/.gitkeep 삭제 (노트가 생겨 불필요)
## 검증 (validate_kb.py v2)
노트 44건, registry 27건, ERROR 0, WARN 7(기존 W20과 동일), 단위 테스트 10건 통과

# 변경 내역 (v7, 2026-11-30): A-SPICE 지식 추가

## 추가 (content/02-A-SPICE/, 6건)
- Provisional Assessor Training Material KAATA (입구, 시험 형식)
- A-SPICE Capability Levels and Rating
- A-SPICE Generic Practices CL2 CL3
- A-SPICE Assessment Process and Techniques
- A-SPICE Process Interpretation Notes
- A-SPICE Engineering and Support Practice Notes

## 수정
- data/source-registry.yaml: ASPICE-005 추가
- hubs/A-SPICE Hub, Topic Hub, Timeline Hub, Organization Hub, overview/Overview, README.md
- automotive-mcu-dev-scaffold/project/evidence-gaps.md (10번 수정, 12번 추가)
- content/02-A-SPICE/.gitkeep 삭제 (노트가 생겨 불필요)

## 검증 (validate_kb.py v2)
노트 38건, registry 22건, ERROR 0, WARN 7(기존 W20과 동일), 단위 테스트 10건 통과

# 변경 내역 (2026-11-30)

## 적용 방법
1. 이 zip의 내용을 AI_Storage 저장소 루트에 복사(덮어쓰기)
2. `bash MIGRATE.sh` (이전 위치 파일 삭제 + 검증 실행)
3. `automotive-mcu-dev-scaffold/`는 **private 저장소**를 새로 만들어 그 루트에 복사 (README 참고)
4. 브랜치/PR로 올리면 CI가 자동 검증

## 조치 항목
| # | 조치 | 상태 |
|---|---|---|
| 1 | 원문 보관 체계 (dev 저장소 scaffold, SHA-256 기록 스크립트, registry 반영 패치) | 파일 준비 완료. 저장소 생성과 PDF 다운로드는 사용자 환경에서 실행 필요 |
| 2 | automotive-mcu 전용 CI + 검증기 v2 | 완료. 단위 테스트 10건 통과, 현재 KB 검증 ERROR 0 |
| 3 | TLE9877 Overview의 UART·"진단용" ADC·접합온도 | 사양표에서 분리해 "대조 대기"로 이동. 데이터시트 원문 확인은 못 함 |
| 4 | A-SPICE, 자동차 SW 이슈 허브 추가, "수집 완료" 문구 수정 | 완료 (지식 노트는 수령 대기) |
| 5 | 날짜 불일치(IFX-004), last_verified 불일치, 대화 흔적, 빈 껍데기 | 정리 및 기록. IFX-004 날짜는 개정 이력 확인 전까지 미확정 |
| 6 | registry 정규화(모든 항목 동일 필드), A-SPICE 공식 배포처 4건 후보 등록 | 완료 |

## 구조 변경
- `content/Overview.md`, `content/TLE9877 Overview.md` → `overview/`
- `content/01-MCU-Driver-Develop/` (12), `content/02-A-SPICE/`, `content/03-Automotive-SW-Issues/`, `content/04-ETC/` (2)
- `hubs/`에 카테고리별 Hub 4개 추가. Topic/Organization/Country/Timeline Hub는 원문을 다시 읽지 못해 새로 작성했습니다. 기존 내용과 비교 후 병합하세요.
- frontmatter에 `category`, `confidentiality: public` 추가

## 검증 결과 (validate_kb.py v2)
# Knowledge Base Validation Report

- 노트 수: 26
- registry source 수: 16
- ERROR: 0  /  WARN: 7
- 결과: PASSED

## WARN

| 코드 | 위치 | 내용 |
|---|---|---|
| W20 | data/source-registry.yaml | IFX-001: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-002: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-003: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-004: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-005: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-006: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |
| W20 | data/source-registry.yaml | IFX-010: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가) |

## 2026-11-30 추가: ST SPC5 FCCU 노트
- `content/01-MCU-Driver-Develop/`에 노트 3건 추가: AN5013, AN5254, 두 문서 비교
- `data/source-registry.yaml`에 ST-001, ST-002 추가 (evidence_level: Supported, url은 https://www.st.com/content/st_com/en.html)
- `hubs/MCU Driver Develop Hub.md`에 STMicroelectronics 섹션 추가
- 검증기: 지식 노트 29건, ERROR 0, WARN 7 (IFX Confirmed 원문 미보관)

## v5
- `hubs/MCU Driver Develop Hub.md` 복구 (v4에서 삭제했던 것을 되살림). 이 Hub를 가리키던 wikilink와 표 링크도 v3 상태로 되돌림
- ST-001, ST-002의 url은 https://www.st.com/content/st_com/en.html 유지

## v6
- Infineon TLE994x/TLE995x 자료 3건을 `content/01-MCU-Driver-Develop/`에 노트로 추가 (사용자 제공 PDF 사본 기준, 전체 텍스트 확인)
  - `TLE994x TLE995x Datasheet.md` (Rev. 1.00, 2025-07-07, 69쪽)
  - `TLE994x TLE995x Datasheet Addendum.md` (사이버보안 부록, Rev. 1.00, 2025-07-07, 7쪽, 원문 "restricted")
  - `TLE994x 5x Getting Started.md` (응용노트 Rev. 1.10, 2024-08-02, 13쪽, 원문 "Confidential")
- `data/source-registry.yaml`에 IFX-011, IFX-012, IFX-013 추가 (evidence_level: Supported, archive_status: not_downloaded). url은 제품 페이지(TLE9954EQW40)이며 문서별 PDF 주소는 확인하지 못해 넣지 않음
- `hubs/Infineon Collection.md`, `hubs/MCU Driver Develop Hub.md`, `hubs/Timeline Hub.md`, `hubs/Topic Hub.md`, `overview/Overview.md` 갱신
- 검증기: 지식 노트 32건, ERROR 0, WARN 7 (IFX Confirmed 원문 미보관, 이전과 동일), 단위 테스트 10건 통과
- 공개 저장소 반영 전 확인: Addendum은 "restricted", Getting Started는 "Confidential" 표기가 있는 문서입니다. 노트는 내부 포털 주소와 이슈 번호를 빼고 요약했지만 배포 조건은 확인이 필요합니다.

