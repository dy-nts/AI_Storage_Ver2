---
id: HUB-ECWF-001
title: "ECWF Hub"
type: hub
status: active
evidence_level: Inferred
confidentiality: public
source_ids: []
tags: [hub, ecwf]
related: []
---
# ECWF 이슈
폴더: `content/03-Automotive-SW-Issues/ECWF/`
## 현재 상태
사내 FMA 이슈 보고서 8건에서 만든 노트 8건이 있습니다. 모두 보고서 요약이며 재현·공식 근거가 없어 근거수준은 Reported 이하입니다.
## 이슈 목록
| 이슈 | 현상 | 상태 | 노트 |
|---|---|---|---|
| ECWFME1-562 | Return PP 시 Under PP 발생 | resolved (SW 튜닝 완료로 기재) | [[ECWFME1-562 Under PP 현상 발생]] |
| ECWFME1-563 | 적설 내구시험 중 정지 | open (보고서 미작성) | [[ECWFME1-563 적설 내구시험 중 정지]] |
| ECWFME1-568 | WET 환경 반전 시 타격 소음 | wontfix (SW 변경 없음) | [[ECWFME1-568 반전 시 타격 소음]] |
| ECWFME1-571 | Semi Wet 환경 Return PP 시 충격·떨림 | open (조건부 PASS, 추후 개선 검토) | [[ECWFME1-571 Return PP 간헐적 충격 및 떨림]] |
| ECWFME1 Issue 120-00 | 시험차량 브러쉬 탄화에 의한 정지 | open (원인·대책 미기재) | [[ECWFME1 Issue 120-00 시험차량 브러쉬 탄화]] |
| ECW Total (TP 미사용핀) | 미사용 핀 Pull-Down·GND 처리 누락 (Front/Rear TLE9877, Rear TLE9853) | open (Front SW 개선만 제시, 검증 결과 없음) | [[ECW Total TP 미사용핀 Pull-Down 누락]] |
| ECW Total (내구) | 내구 100만 Cycle 이후 모터 Stuck | open (가설과 SW 개선안, 검증 결과 없음) | [[ECW Total 내구 평가 중 모터 Stuck]] |
| ECWFGN7-21372 | PP 이동·외력 이동 시 0A~5A 전류 지속 출력 | open (개선안 제시, 검증 결과 없음) | [[ECWFGN7-21372 PP 외력 이동 시 전류 지속 소비]] |
## 공통 키워드
- Return PP·PP 복귀: 562(오버런, 게인·감속 구간), 571(Semi Wet 미끄러짐), GN7-21372(PP 복귀 반복과 전류 지속)
- 정지·고장: 563(적설), 120-00(브러쉬 탄화, Stall 감지), ECW Total 내구(100만 Cycle 후 Stuck, SNOW_Block)
- Stall 감지·Duty 제어: 120-00, ECW Total 내구(I Gain 영역 Duty 보상), GN7-21372(Small Rotate Duty)
- 하드웨어·포트 설정: ECW Total TP(미사용 핀 Pull-Down, GND 누락)
## 작성 규칙
- 고객사명, 공장명, 담당자 이름, 납품 수량은 노트에 옮기지 않습니다.
- 보고서의 "추정"은 추정으로, 이 노트의 해석은 "해석"으로 구분해 표시합니다.
[[Automotive SW Issues Hub]] · [[Topic Hub]]
