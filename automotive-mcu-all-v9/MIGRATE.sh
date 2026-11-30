#!/usr/bin/env bash
# AI_Storage 저장소 루트에서 실행. 이 zip의 내용을 먼저 저장소 위에 복사한 뒤 아래를 실행합니다.
# 이전 위치의 파일을 삭제해 같은 이름의 노트가 두 곳에 남지 않게 합니다.
set -euo pipefail
cd automotive-mcu
git rm -q --ignore-unmatch \
  "content/Overview.md" "content/TLE9877 Overview.md" "content/Glossary.md" "content/ALLDATASHEET.md" \
  "content/Infineon Community.md" "content/Infineon Digital Documentation.md" "content/S32K3xx Datasheet.md" \
  "content/TLE986x TLE987x Errata.md" "content/TLE986x TLE987x FAQ.md" "content/TLE9877 vs TLE9879.md" \
  "content/TLE9877QXA40 Datasheet.md" "content/TLE9877QXA40 Product.md" "content/TLE9879-2QXA40 Datasheet.md" \
  "content/TLE9879QXA40 Product.md" "content/TLE987x FOC Getting Started.md" "content/TLE987x User Manual.md"
cd ..
python automotive-mcu/scripts/validate_kb.py automotive-mcu
