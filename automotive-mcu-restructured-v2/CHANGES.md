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
- `data/source-registry.yaml`에 ST-001, ST-002 추가 (evidence_level: Supported, url은 임시로 st.com 최상위 주소)
- `hubs/MCU Driver Develop Hub.md`에 STMicroelectronics 섹션 추가
- 검증기: 지식 노트 29건, ERROR 0, WARN 7 (IFX Confirmed 원문 미보관)
