---
id: NOTE-SWISSUE-007
title: "ECW Total 내구 평가 중 모터 Stuck"
type: issue
category: sw-issues
status: active
evidence_level: Reported
confidentiality: public
applies_to: [ECW 와이퍼 제어기 (HW A.01, SW 버전 미기재)]
issue_status: open
reproduced: false
source_ids: [ECWF-007]
last_verified: 2026-11-30
aliases: [내구 평가 모터 Stuck, 100만 Cycle 정지]
tags: [sw-issue, ecwf, wiper, durability, stuck, stall, pi-control, i-gain, snow-block]
related: []
---
# ECW Total 내구 평가 중 모터 Stuck
## 한눈에 보기
- 내구 평가에서 100만 Cycle 이후 모터가 정지(Stuck)했습니다.
- 보고서는 원인을 "가설"로만 제시합니다. PI 제어의 I Gain 영역에서 Error 누적량이 적으면 Duty 보상이 적어 기동 토크가 내구 후 커진 정지 마찰력을 넘지 못하고, 그 결과 Stall로 감지된다는 설명입니다.
- 개선안은 SNOW_Block 구간을 1초 이상 벗어나지 못하면 Full Duty의 15%를 추가하고 최대 45%까지 올리는 로직입니다. 개선 후 검증 결과는 보고서에 없습니다.
## 증상
- 현상(1쪽): 내구 평가 중 모터 정지(Stuck). 내구 100만 Cycle 이후 정지.
- 발생 환경(1쪽): HW 버전 A.01, SW 버전 미기재("?"), 제품 Lot 미기재("?"). 차종과 시험 장소는 고객사·시설 정보라 노트에 옮기지 않았습니다.
- 정지 이후 상태: 보고서 2쪽 도식은 "모터 Stall 감지"로 끝납니다. 정지 후 복구 여부는 보고서에 없습니다.
## 원인
- 보고서의 가설 1(2쪽): "I Gain 제어 영역에서 Error 양에 따른 Duty 출력량 저조 발생".
- 보고서가 그리는 인과 사슬:
  1. 내구 후 모터 정지 마찰력이 증가합니다.
  2. 기동 시 모터 토크가 높아진 정지 마찰력을 넘지 못해 동작하지 못합니다(정지 마찰력 > 모터 토크).
  3. PI 제어에서 (1) Error 누적량이 부족하고 (2) Error 양에 따른 Duty 상승량이 부족해 Duty 출력이 충분히 올라가지 않습니다.
  4. 결과적으로 모터 Stall로 감지됩니다.
- 1쪽 가설 문장에는 "Error가 쌓이는 양이 비교적 적을 경우 I Gain 영역에서 Duty 보상 값이 현저히 적어 Duty 출력이 지속되는 현상"이라고 적혀 있고, 2쪽에는 "Duty 출력이 기존 대비 장시간 지속"이라고 적혀 있습니다. 여기서 "지속"은 낮은 Duty가 오래 이어진다는 뜻으로 읽힙니다(해석).
- 이 가설을 확인한 측정(Duty, Error 파형, 마찰력)은 보고서에 없습니다. 정지 마찰력이 실제로 증가했는지, 마찰이 증가한 원인(마모, 윤활 등)도 없습니다.
## 해결·우회
- SW 개선안(3쪽 S/W Improvement):
  - 조건: 1초 이상 SNOW_Block 구간을 벗어나지 못하는 경우.
  - 동작: Full Duty의 15%만큼의 Duty 값을 추가하며 최대 45%까지.
  - AS-IS: 관련 로직 없음.
  - TO-BE: 흐름도(Flow Chart) 칸은 이 사본에서 텍스트로 확인되지 않았습니다.
- 해석: "최대 45%"는 15%씩 최대 3단계 가산하는 구조로 읽히지만 가산 간격과 단계 수는 보고서에 없습니다.
- SNOW_Block의 정의와 진입 조건은 보고서에 없습니다. 이름으로 보아 적설 감지에 따른 구간으로 보입니다(해석). 같은 지식창고의 [[ECWFME1-563 적설 내구시험 중 정지]] 노트는 미작성 양식이라 연결 근거는 없습니다.
## 재현·검증
- 100만 Cycle 내구 평가에서 발생했다는 점이 유일한 재현 정보입니다. 재현 절차와 발생 빈도는 없어 `reproduced: false`로 둡니다.
- 개선안 적용 후 내구 재시험, 정지 마찰력 측정, 추가 Duty가 모터·브러쉬에 미치는 영향(발열, 전류)은 보고서에 없습니다.
## 근거
- Source ID: ECWF-007
- 위치: 슬라이드 1(현상, 가설, 발생 환경), 2(가설 1 인과 도식), 3(SW 개선)
- 요약인지 해석인지: 요약. "해석"으로 표시한 부분은 이 노트의 해석입니다.
## 관련 문서
- [[ECWF Hub]] · [[Automotive SW Issues Hub]]
