---
id: HOME-001
title: "자동차 SW 개발 Knowledge Base Home"
type: hub
status: active
evidence_level: Inferred
confidentiality: public
source_ids: []
tags: [hub, knowledge-base]
aliases: [Home]
---
# 자동차 SW 개발 Knowledge Base
## Start here
- [[Overview]] — 목적, 범위, 수집 현황
- [[TLE9877 Overview]] — TLE9877 개발 개요 (별도 분리)
- [[Topic Hub]] · [[Organization Hub]] · [[Country Hub]] · [[Timeline Hub]]
- [[Glossary]]
## Contents
| 번호 | 카테고리 | 폴더 |
|---|---|---|
| 1 | [[MCU Driver Develop Hub]] | `content/01-MCU-Driver-Develop/` |
| 2 | [[A-SPICE Hub]] | `content/02-A-SPICE/` |
| 3 | [[Automotive SW Issues Hub]] | `content/03-Automotive-SW-Issues/` |
| 4 | [[ETC Hub]] | `content/04-ETC/` |
## Research workflow
1. `data/source-registry.yaml`에 Source를 등록합니다.
2. 공식 원문을 확인하고 dev 저장소에 보관합니다(보관 전에는 `archive_status: not_downloaded`).
3. `templates/`의 템플릿으로 Note를 작성하고 해당 카테고리 폴더에 둡니다.
4. 관련 Note를 wikilink로 연결하고 Hub에 등록합니다.
5. Evidence Level과 `last_verified`를 기록합니다.
6. PR을 올리면 CI(`validate-automotive-mcu`)가 자동 검증합니다. ERROR가 있으면 병합할 수 없습니다.
