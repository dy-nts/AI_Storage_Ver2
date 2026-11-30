---
id: HUB-ASPICE-001
title: "A-SPICE Hub"
type: hub
status: active
evidence_level: Inferred
confidentiality: public
source_ids: []
tags: [hub]
related: []
---
# A-SPICE
폴더: `content/02-A-SPICE/`
## 현재 상태
intacs Provisional Assessor 교육자료(ASPICE-005)에서 만든 노트 6건이 있습니다. PAM 원문(ASPICE-002~004)은 아직 열람하지 못했습니다.
## 노트
- 입구: [[Provisional Assessor Training Material KAATA]] — 자료 구성, 과정 목표, 시험 형식
- 평가 개념: [[A-SPICE Capability Levels and Rating]] — CL 0~5, N·P·L·F 척도, 등급 원칙, N.A. 금지
- CL2·3: [[A-SPICE Generic Practices CL2 CL3]] — GP 요지와 등급 일관성 가이드
- 평가 실무: [[A-SPICE Assessment Process and Techniques]] — 평가 절차, 문서 검토, 인터뷰, 기록
- 해석: [[A-SPICE Process Interpretation Notes]] — 용어와 프로세스 간 경계
- 프로세스별 권고: [[A-SPICE Engineering and Support Practice Notes]] — SYS, SWE, 테스트, 추적성, SUP, MAN 등
## 알려진 한계
- 교육자료는 PAM 원문이 아니며 이미지형 PDF를 OCR로 읽었습니다. PAM 절 번호와 BP·GP 문구는 대조 전입니다.
- 자료는 Automotive SPICE v3.0/3.x를 언급합니다. 노트의 `aspice_version: "3.1"`은 검증기 허용값 중 가까운 값이며 추정입니다. PAM 4.0과는 프로세스 구성이 다르므로(예: SYS.1, SUP.2, SUP.4 등) 4.0에 그대로 적용하지 마세요.
## 공식 배포처 후보 (registry, 원문 미열람)
- ASPICE-001 VDA QMC Automotive SPICE 배포 페이지
- ASPICE-002 PAM 3.1 (2017-11-01), ASPICE-003 PAM 4.0 (2023-11-29), ASPICE-004 PAM 4.1 Preview
## 자동 검증 규칙 (CI)
- `source_ids` 필수, registry에 존재해야 함
- `aspice_version`은 3.1 또는 4.0
- `process_ids`는 SWE.1 같은 형식 권장
- `## 근거`, `## 검증 상태` 섹션 필수
- Confirmed는 공식 출처가 있어야 함
- `confidentiality`가 public이 아니면 공개 저장소에 병합 불가
- PAM 원문을 길게 옮겨 쓰지 말고 요약과 절 번호로 연결합니다(저작권)
[[Overview]] · [[Topic Hub]]
