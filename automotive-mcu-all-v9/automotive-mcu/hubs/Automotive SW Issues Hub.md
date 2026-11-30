---
id: HUB-SWISSUE-001
title: "Automotive SW Issues Hub"
type: hub
status: active
evidence_level: Inferred
confidentiality: public
source_ids: []
tags: [hub]
related: []
---
# 자동차 SW 개발 이슈
폴더: `content/03-Automotive-SW-Issues/`
## 현재 상태
사내 FMA 이슈 보고서에서 만든 ECWF 노트 8건이 있습니다. 새 지식은 `templates/sw-issue-note.md`로 노트를 만들고 프로젝트별 하위 폴더에 두며 이 Hub에 등록합니다.
## 프로젝트별 폴더
- ECWF: `content/03-Automotive-SW-Issues/ECWF/` — [[ECWF Hub]]
## 자동 검증 규칙 (CI)
- `applies_to`(MCU·툴·버전), `issue_status`(open/workaround/resolved/wontfix), `reproduced`(true/false) 필수
- `## 증상`, `## 원인`, `## 해결·우회`, `## 재현·검증` 섹션 필수
- 재현되지 않았고 공식 출처도 없는 이슈는 Reported 이하로 표기
- 사내 기밀·고객사 정보는 공개 저장소에 올리지 않습니다(`confidentiality`가 public이 아니면 실패)
## 관련 자료
- 제조사 Errata: [[TLE986x TLE987x Errata]]
- 제조사 커뮤니티: [[Infineon Community]]
[[Overview]] · [[Topic Hub]]
