---
id: NOTE-IFX-006
title: "TLE986x TLE987x Errata"
type: reference
category: mcu-driver-develop
status: active
evidence_level: Confirmed
confidentiality: public
source_ids: [IFX-006]
last_verified: 2026-10-26
tags: [infineon, mcu]
related: []
---
# TLE986x TLE987x Errata
- 공식 출처: [TLE986x TLE987x Errata](https://www.infineon.com/assets/row/public/documents/10/52/infineon-tle986x-tle987x-err-erratasheet-en.pdf)
- 확인 범위: PDF 본문 일부 확인
- 버전: 1.6
- 날짜: 2025-09-15
- 확인일: 2026-10-26
- 원문 파일: 미보관. 링크와 확인한 내용의 요약만 수집했습니다. (dev 저장소 보관 전)
## 확인 내용
4쪽 1.1절: UH step의 USER_ERASE_SECTOR, USER_ERASEPG, USER_PROG는 RAM 0x18000014를 덮어쓴다. 사용자 코드는 해당 위치를 사용하지 않아야 하며 UI step에서 수정되었다. (원문 미보관 상태의 요약이므로 dev 저장소 보관 후 재대조)

## 날짜 확인 필요
- 표지 날짜가 IFX-004와 같은 2025-09-15로 기록되어 있습니다. 우연의 일치인지 표지를 다시 확인합니다.

[[Infineon Collection]] · [[MCU Driver Develop Hub]]
