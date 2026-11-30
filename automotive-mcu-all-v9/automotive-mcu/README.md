# automotive-mcu (자동차 SW 개발 Knowledge Base)
Obsidian 보관함으로 열어 사용합니다. 시작점은 `HOME.md`입니다.

## 구조
| 경로 | 내용 |
|---|---|
| `HOME.md` | 시작점 |
| `overview/` | Overview, TLE9877 Overview (콘텐츠와 분리) |
| `content/01-MCU-Driver-Develop/` | MCU 자료 (Infineon, NXP) |
| `content/02-A-SPICE/` | A-SPICE 지식 (intacs Provisional Assessor 교육자료 기반 6건) |
| `content/03-Automotive-SW-Issues/` | 자동차 SW 개발 이슈 (프로젝트별 하위 폴더, 현재 `ECWF/` 8건) |
| `content/04-ETC/` | 보조 검색처, 용어집 |
| `hubs/` | Topic, Organization, Country, Timeline, 카테고리별 Hub |
| `data/source-registry.yaml` | 출처 목록 (JSON 문법, 모든 항목 동일 필드) |
| `templates/` | 일반, A-SPICE, SW 이슈 노트 템플릿 |
| `scripts/` | `validate_kb.py` v2와 단위 테스트 |

## 검증
```
python scripts/validate_kb.py .                          # ERROR가 있으면 종료 코드 1
python scripts/validate_kb.py . --strict                 # WARN도 실패 처리
python scripts/validate_kb.py . --report reports/validation-report.md
python scripts/validate_kb.py . --check-urls             # registry URL 도달성(네트워크 필요)
python -m unittest discover -s scripts -v                # 검증기 자체 테스트
```
PR을 올리면 `.github/workflows/validate-automotive-mcu.yml`이 같은 검증을 자동 실행합니다.

## 원칙
- 근거수준: Confirmed > Supported > Reported > Inferred > Unverified
- 공개 저장소에는 공식 URL 링크와 요약만 둡니다. 원문 PDF와 SHA-256은 비공개 dev 저장소에 보관합니다.
- 사내 기밀·고객사 정보는 올리지 않습니다 (`confidentiality: public` 만 허용).
