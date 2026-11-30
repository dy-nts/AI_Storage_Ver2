---
id: NOTE-SWISSUE-004
title: "ECWFME1-571 Return PP 간헐적 충격 및 떨림"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECWF ME1 와이퍼 제어기 SW, 27MY]
issue_status: open
reproduced: false
source_ids: [ECWF-004]
last_verified: 2026-11-30
aliases: [ECWFME1-571]
tags: [sw-issue, ecwf, wiper, return-pp, semi-wet, vibration, 27my]
related: []
---
# ECWFME1-571 Return PP 간헐적 충격 및 떨림
## 한눈에 보기
- Semi Wet 환경에서 Return PP 시 Parking(PP) 부근에 간헐적으로 충격과 떨림이 발생합니다.
- 보고서의 원인 추정은 모터가 Park angle에 도달했지만 PP 부근의 물기 때문에 미끄러진다는 것입니다.
- 튜닝 일정이 부족해 이번에는 SW를 바꾸지 않고 조건부 PASS로 확정했고, 개선은 추후 검토로 남았습니다.
## 증상
- 시점·위치: Return PP 시, PP 부근.
- 환경: Semi Wet.
- 현상: 간헐적 충격과 떨림.
- 정량 데이터(진동 크기, 발생 빈도)는 보고서에 없습니다. 2쪽에 캡처 이미지 1장이 있으나 판독하지 못했습니다.
## 원인
- 보고서 기재: "Semi Wet 상태에서 모터는 Park angle에 도달하였지만, PP 부근 물기로 인해 미끄러져서 발생하는 것으로 추정됨". 추정이며 확인 시험은 기재되지 않았습니다.
## 해결·우회
- 배터리 환경에서 시험했을 때 발생 빈도와 강도가 줄었다고 합니다(전원 조건과 발생의 관련은 이 사실만 있고 원인은 분석되지 않았습니다).
- 튜닝 일정이 부족해 "추후 개선 검토"로 두고 조건부 PASS 처리했습니다.
- 최종 결정: 변경 없이 SW 확정.
- 개선 후속은 열려 있으므로 `issue_status`는 `open`으로 둡니다.
## 재현·검증
- 재현 절차와 시험 횟수는 보고서에 없어 `reproduced: false`로 둡니다.
- 관련 사례: Return PP 게인·감속 파라미터와 오버런을 다룬 [[ECWFME1-562 Under PP 현상 발생]]. 이 보고서는 두 이슈의 연관을 언급하지 않으므로 연관성은 확인되지 않았습니다.
## 근거
- Source ID: ECWF-004
- 위치: 슬라이드 1(현상), 2(원인 추정), 3(SW 개선: 조건부 PASS)
- 요약인지 해석인지: 요약.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]]
