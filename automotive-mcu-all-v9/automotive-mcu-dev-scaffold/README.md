# automotive-mcu-development-knowledge-base-dev (비공개)
공개 저장소에 둘 수 없는 원문 보관 체계입니다. **반드시 private 저장소**로 만드세요.

## 만드는 순서
1. GitHub에서 private 저장소 `automotive-mcu-development-knowledge-base-dev`를 만듭니다.
2. 이 폴더의 내용을 저장소 루트에 복사합니다.
3. 공개 저장소(AI_Storage)를 같은 상위 폴더에 clone합니다.
4. 아래를 실행합니다. 공개 PDF(datasheet, errata)만 내려받아 SHA-256을 기록합니다.
```
python scripts/archive_sources.py --registry ../AI_Storage/automotive-mcu/data/source-registry.yaml
```
5. 출력된 `registry-patch.json`의 `archive_status`, `sha256` 값을 공개 저장소 registry에 반영하는 PR을 올립니다. 원문 PDF 자체는 공개 저장소에 올리지 않습니다.
6. 로그인이 필요한 문서(IFX-007/008/009)는 직접 내려받아 `sources/`에 넣고 `--add-local ID 파일경로`로 등록합니다.

## 구성
| 경로 | 내용 |
|---|---|
| `sources/` | 원문 PDF (대용량이면 Git LFS 권장) |
| `data/source-archive.yaml` | 보관 이력: 출처 ID, 파일명, SHA-256, 크기, 내려받은 시각 |
| `project/evidence-gaps.md` | 근거 공백 목록 |
| `scripts/archive_sources.py` | 다운로드·해시·기록 도구 (표준 라이브러리만 사용) |

## 주의
- 공개 저장소의 `validate_kb.py`는 `sources/`, `project/`, `data/source-archive.yaml`이 공개 저장소에 있으면 ERROR로 처리합니다. 이 파일들은 이 저장소에만 둡니다.
- 제조사 문서의 재배포 조건은 문서별로 다릅니다. 공개하지 않는 private 보관본으로만 사용하세요.
