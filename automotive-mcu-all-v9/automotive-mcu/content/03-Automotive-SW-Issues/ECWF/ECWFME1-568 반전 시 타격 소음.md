---
id: NOTE-SWISSUE-003
title: "ECWFME1-568 반전 시 타격 소음"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECWF ME1 와이퍼 제어기 SW, 27MY]
issue_status: wontfix
reproduced: false
source_ids: [ECWF-003]
last_verified: 2026-11-30
aliases: [ECWFME1-568, 반전음]
tags: [sw-issue, ecwf, wiper, reversal-noise, wet, arm-blade-play, 27my]
related: []
---
# ECWFME1-568 반전 시 타격 소음
## 한눈에 보기
- WET 환경에서 와이퍼가 반전하는 위치 부근에서 타격 소음이 났고, 완성차 고객사 공장의 품질팀이 문제를 제기했습니다.
- 보고서의 원인 추정은 Arm과 Blade 사이의 유격이며, SW 개선은 "변경 없음"입니다.
## 증상
- 시점·위치: WET 환경에서 반전 시, 반전 부근.
- 현상: 타격 소음(반전음). 소음 크기·주파수 등 정량 데이터는 보고서에 없습니다.
- 경위: 고객사 공장 품질팀이 반전 소음 이슈를 제기했습니다.
## 원인
- 보고서 기재: "Arm/Blade 유격으로 인한 소음 발생으로 추정". 확인 시험 결과는 보고서에 없고 추정 단계입니다.
## 해결·우회
- 고객사 공장에서 실차 튜닝을 수행했고(3월 18일, 담당자 2명), 튜닝 결과를 메일로 보냈습니다. 메일 제목에 "각하속도(상하 반전음) 개선 SW 튜닝"이 쓰여 있어 반전 구간 속도 조정이 튜닝 대상이었던 것으로 보입니다(해석, 메일 원문은 열람하지 못함).
- 다음 날(3월 19일) 고객사 품질팀과 반전 소음 협의를 마쳤습니다. 협의 결과의 구체적 내용은 보고서에 없습니다.
- 최종 SW 개선 칸은 "변경 없음"입니다. 즉 실차 튜닝 결과가 SW에 반영되지 않았거나 기존 값과 같았는지는 보고서만으로 알 수 없습니다.
- 연도는 표기되지 않았고 제목의 27MY로 보아 27MY 대응 기간으로 추정됩니다(해석).
- 이 노트에서는 SW를 바꾸지 않기로 한 상태를 `wontfix`로 표기합니다.
## 재현·검증
- 실차(고객사 공장)에서 확인된 현상이며 재현 조건과 환경은 보고서에 없어 `reproduced: false`로 둡니다.
- 튜닝 전후 소음 비교 결과는 보고서에 없습니다.
## 근거
- Source ID: ECWF-003
- 위치: 슬라이드 1(현상), 2(SW Design: 실차 튜닝·협의 경위), 3(원인), 4(SW 개선)
- 요약인지 해석인지: 요약. "해석"으로 표시한 부분은 이 노트의 해석입니다.
- 공개 저장소 반영을 위해 고객사 공장명과 담당자 이름은 옮기지 않았습니다.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]]
