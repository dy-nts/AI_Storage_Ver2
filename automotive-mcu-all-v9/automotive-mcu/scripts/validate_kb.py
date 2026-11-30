#!/usr/bin/env python3
"""Knowledge Base validator v2 (표준 라이브러리만 사용).

사용법:
  python scripts/validate_kb.py <KB 루트> [--strict] [--report FILE] [--json] [--check-urls]

종료 코드: ERROR가 있으면 1, --strict 이면 WARN도 실패로 처리.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date
from pathlib import Path

REQUIRED = ("title", "type", "status", "evidence_level")
STATUS = {"draft", "active", "superseded", "archived"}
LEVELS = {"Unverified": 0, "Inferred": 1, "Reported": 2, "Supported": 3, "Confirmed": 4}
NOTE_DIRS = ("content", "hubs", "overview")
PRIVATE_PATHS = ("sources", "project", "gcp", "data/source-archive.yaml", "data/source-candidates.json")
CATEGORY_BY_DIR = {
    "01-MCU-Driver-Develop": "mcu-driver-develop",
    "02-A-SPICE": "a-spice",
    "03-Automotive-SW-Issues": "sw-issues",
    "04-ETC": "etc",
}
EXEMPT_TYPES = {"hub", "glossary"}          # 출처 없이도 허용되는 구조/용어 노트
CONFIDENTIALITY_OK = {None, "public"}
ISSUE_STATUS = {"open", "workaround", "resolved", "wontfix"}
ASPICE_VERSIONS = {"3.1", "4.0"}
PROCESS_ID = re.compile(r"^(ACQ|SPL|SYS|SWE|HWE|MLE|VAL|SUP|MAN|PIM|REU)\.\d+$")
REGISTRY_REQUIRED = ("id", "title", "organization", "source_type", "url", "official",
                     "evidence_level", "last_verified", "review_status", "archive_status")

WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FENCE = re.compile(r"```.*?```", re.S)
CONVERSATION_TRACE = re.compile(r"질문의|질문하신|요청하신|사용자가 (물어|요청)|위 대화|as you asked", re.I)
OVERCLAIM = re.compile(r"수집을 완료|수집 완료|전수 (확인|검토)|모두 확인했|검증을 완료")
EMPTY_ROW = re.compile(r"^\|(\s*\|)+\s*$", re.M)


@dataclass
class Issue:
    level: str   # ERROR | WARN
    code: str
    path: str
    message: str


def _scalar(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v in ("", "null", "~"):
        return None
    if v == "true":
        return True
    if v == "false":
        return False
    return v


def parse_frontmatter(text: str):
    """(dict|None, body). 단순 YAML(스칼라, [a, b], '- item' 목록)만 해석."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    raw, body = text[4:end], text[end + 4:]
    data: dict = {}
    key = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        stripped = line.strip()
        if line[0] in " \t" or stripped.startswith("- "):
            if stripped.startswith("- ") and key is not None:
                if not isinstance(data.get(key), list):
                    data[key] = []
                data[key].append(_scalar(stripped[2:]))
            continue
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        key, v = k.strip(), v.strip()
        if v.startswith("["):
            inner = v[1:v.rfind("]")] if "]" in v else v[1:]
            data[key] = [_scalar(x) for x in inner.split(",") if x.strip()]
        else:
            data[key] = _scalar(v)
    return data, body


def valid_date(v) -> bool:
    if not isinstance(v, str) or not DATE_RE.match(v):
        return False
    try:
        date.fromisoformat(v)
        return True
    except ValueError:
        return False


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def has_section(body: str, name: str) -> bool:
    return re.search(r"^#{2,3}\s+" + re.escape(name), body, re.M) is not None


def collect_notes(root: Path):
    notes = []
    home = root / "HOME.md"
    if home.exists():
        notes.append(home)
    for folder in NOTE_DIRS:
        p = root / folder
        if p.exists():
            notes.extend(sorted(p.rglob("*.md")))
    return notes


def load_registry(root: Path, issues: list[Issue]):
    path = root / "data" / "source-registry.yaml"
    if not path.exists():
        issues.append(Issue("ERROR", "E16", "data/source-registry.yaml", "source registry 파일이 없습니다"))
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        issues.append(Issue("ERROR", "E16", "data/source-registry.yaml", f"JSON 파싱 실패: {exc}"))
        return {}
    registry, rel = {}, "data/source-registry.yaml"
    for s in data.get("sources", []):
        sid = s.get("id")
        if not sid:
            issues.append(Issue("ERROR", "E15", rel, "id가 없는 source 항목이 있습니다"))
            continue
        if sid in registry:
            issues.append(Issue("ERROR", "E15", rel, f"중복 source id {sid}"))
        registry[sid] = s
        missing = [k for k in REGISTRY_REQUIRED if k not in s]
        if missing:
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: 필수 필드 누락 {missing}"))
        if s.get("evidence_level") not in LEVELS:
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: evidence_level 값이 올바르지 않습니다 ({s.get('evidence_level')})"))
        if not str(s.get("url", "")).startswith("https://"):
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: url은 https:// 이어야 합니다"))
        if not isinstance(s.get("official"), bool):
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: official은 true/false 여야 합니다"))
        if not valid_date(s.get("last_verified")):
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: last_verified 날짜 형식 오류 ({s.get('last_verified')})"))
        if s.get("publication_date") not in (None, "") and not valid_date(s.get("publication_date")):
            issues.append(Issue("ERROR", "E15", rel, f"{sid}: publication_date 날짜 형식 오류"))
        if s.get("evidence_level") == "Confirmed" and s.get("archive_status") in ("not_downloaded", None):
            issues.append(Issue("WARN", "W20", rel, f"{sid}: Confirmed 이지만 원문이 보관되지 않았습니다 (재검증 불가)"))
    return registry


def check_aspice(fm, body, rel, issues):
    if fm.get("type") in EXEMPT_TYPES:
        return
    if not as_list(fm.get("source_ids")):
        issues.append(Issue("ERROR", "E30", rel, "A-SPICE 노트는 source_ids가 필요합니다"))
    if str(fm.get("aspice_version")) not in ASPICE_VERSIONS:
        issues.append(Issue("ERROR", "E31", rel, f"aspice_version은 {sorted(ASPICE_VERSIONS)} 중 하나여야 합니다 (현재: {fm.get('aspice_version')})"))
    pids = as_list(fm.get("process_ids"))
    if not pids:
        issues.append(Issue("WARN", "W31", rel, "process_ids(예: SWE.1)가 없습니다"))
    for pid in pids:
        if not PROCESS_ID.match(str(pid)):
            issues.append(Issue("WARN", "W32", rel, f"알 수 없는 process id 형식: {pid}"))
    for sec in ("근거", "검증 상태"):
        if not has_section(body, sec):
            issues.append(Issue("ERROR", "E32", rel, f"'## {sec}' 섹션이 필요합니다"))


def check_swissue(fm, body, rel, registry, issues):
    if fm.get("type") in EXEMPT_TYPES:
        return
    if not as_list(fm.get("applies_to")):
        issues.append(Issue("ERROR", "E40", rel, "applies_to(적용 대상 MCU/툴/버전)가 필요합니다"))
    if fm.get("issue_status") not in ISSUE_STATUS:
        issues.append(Issue("ERROR", "E41", rel, f"issue_status는 {sorted(ISSUE_STATUS)} 중 하나여야 합니다"))
    if not isinstance(fm.get("reproduced"), bool):
        issues.append(Issue("ERROR", "E42", rel, "reproduced(true/false)가 필요합니다"))
    for sec in ("증상", "원인", "해결·우회", "재현·검증"):
        if not has_section(body, sec):
            issues.append(Issue("ERROR", "E43", rel, f"'## {sec}' 섹션이 필요합니다"))
    ids = as_list(fm.get("source_ids"))
    official = any(registry.get(s, {}).get("official") is True for s in ids)
    lvl = LEVELS.get(fm.get("evidence_level"), 0)
    if fm.get("reproduced") is False and not official and lvl > LEVELS["Reported"]:
        issues.append(Issue("ERROR", "E44", rel, "재현·공식 근거가 없는 이슈는 evidence_level을 Reported 이하로 표기해야 합니다"))


def validate(root: Path):
    issues: list[Issue] = []
    notes = collect_notes(root)
    for private in PRIVATE_PATHS:
        if (root / private).exists():
            issues.append(Issue("ERROR", "E06", private, "비공개 dev 저장소에 두어야 하는 경로입니다"))
    registry = load_registry(root, issues)

    stems: dict[str, list[Path]] = {}
    for p in notes:
        stems.setdefault(p.stem, []).append(p)
    for stem, paths in stems.items():
        if len(paths) > 1:
            issues.append(Issue("ERROR", "E05", stem, "같은 파일명이 여러 곳에 있어 wikilink가 모호합니다: " + ", ".join(str(x.relative_to(root)) for x in paths)))

    seen_ids: dict[str, str] = {}
    inbound: dict[str, int] = {s: 0 for s in stems}
    for p in notes:
        rel = str(p.relative_to(root))
        text = p.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        if fm is None:
            issues.append(Issue("ERROR", "E01", rel, "YAML frontmatter가 없습니다"))
            continue
        missing = [k for k in REQUIRED if k not in fm]
        if missing:
            issues.append(Issue("ERROR", "E02", rel, f"필수 frontmatter 누락 {missing}"))
        if fm.get("status") not in STATUS:
            issues.append(Issue("ERROR", "E03", rel, f"status 값 오류: {fm.get('status')}"))
        level_name = fm.get("evidence_level")
        if level_name not in LEVELS:
            issues.append(Issue("ERROR", "E03", rel, f"evidence_level 값 오류: {level_name}"))
        lvl = LEVELS.get(level_name, 0)
        ntype = fm.get("type")

        doc_id = fm.get("id")
        if doc_id:
            if doc_id in seen_ids:
                issues.append(Issue("ERROR", "E04", rel, f"중복 id {doc_id} ({seen_ids[doc_id]})"))
            seen_ids[doc_id] = rel

        for target in WIKILINK.findall(text):
            target = target.strip()
            if target in stems:
                if target != p.stem:
                    inbound[target] += 1
            else:
                issues.append(Issue("ERROR", "E05", rel, f"깨진 wikilink [[{target}]]"))

        ids = as_list(fm.get("source_ids"))
        for sid in ids:
            if sid not in registry:
                issues.append(Issue("ERROR", "E07", rel, f"source_ids '{sid}'가 registry에 없습니다"))
        known = [registry[s] for s in ids if s in registry]

        if ntype not in EXEMPT_TYPES and lvl >= LEVELS["Supported"]:
            if not ids:
                issues.append(Issue("ERROR", "E08", rel, f"{level_name} 노트는 source_ids가 필요합니다"))
            if not fm.get("last_verified"):
                issues.append(Issue("ERROR", "E11", rel, f"{level_name} 노트는 last_verified가 필요합니다"))
        if ntype in EXEMPT_TYPES and not ids and lvl >= LEVELS["Supported"]:
            issues.append(Issue("WARN", "W10", rel, "출처 없는 구조/용어 노트는 Inferred 이하를 권장합니다"))

        src_levels = [LEVELS[s["evidence_level"]] for s in known if s.get("evidence_level") in LEVELS]
        if src_levels:
            if lvl > max(src_levels):
                issues.append(Issue("ERROR", "E09", rel, f"노트 근거수준({level_name})이 인용 출처의 최고 수준보다 높습니다"))
            elif ntype == "reference" and len(ids) == 1 and lvl != src_levels[0]:
                issues.append(Issue("ERROR", "E09", rel, f"reference 노트 근거수준({level_name})이 registry({known[0]['evidence_level']})와 다릅니다"))
            elif lvl > min(src_levels) and ntype not in EXEMPT_TYPES:
                issues.append(Issue("WARN", "W09", rel, "인용 출처 중 더 낮은 근거수준의 출처가 섞여 있습니다. 주장별 근거를 구분하세요"))
        if level_name == "Confirmed" and ntype not in EXEMPT_TYPES and ids and not any(s.get("official") is True for s in known):
            issues.append(Issue("ERROR", "E17", rel, "Confirmed는 공식(official) 출처가 1개 이상 필요합니다"))

        for field in ("last_verified", "published", "effective", "valid_from", "valid_to"):
            if fm.get(field) and not valid_date(fm[field]):
                issues.append(Issue("ERROR", "E10", rel, f"{field} 날짜 형식은 YYYY-MM-DD 여야 합니다 ({fm[field]})"))
        lv = fm.get("last_verified")
        if valid_date(lv) and known:
            newest = max((s["last_verified"] for s in known if valid_date(s.get("last_verified"))), default=None)
            if newest and lv > newest:
                issues.append(Issue("WARN", "W12", rel, f"last_verified({lv})가 registry 최신 확인일({newest})보다 늦습니다. registry도 갱신하세요"))

        if fm.get("confidentiality") not in CONFIDENTIALITY_OK:
            issues.append(Issue("ERROR", "E14", rel, f"confidentiality={fm.get('confidentiality')} 노트는 공개 저장소에 둘 수 없습니다"))

        parts = p.relative_to(root).parts
        if parts[0] == "content" and len(parts) >= 3 and ntype not in ("hub",):
            expected = CATEGORY_BY_DIR.get(parts[1])
            if expected is None:
                issues.append(Issue("ERROR", "E13", rel, f"알 수 없는 content 폴더: {parts[1]}"))
            elif fm.get("category") != expected:
                issues.append(Issue("ERROR", "E13", rel, f"category는 '{expected}' 여야 합니다 (현재: {fm.get('category')})"))
            if expected == "a-spice":
                check_aspice(fm, body, rel, issues)
            elif expected == "sw-issues":
                check_swissue(fm, body, rel, registry, issues)
        elif parts[0] == "content" and len(parts) < 3:
            issues.append(Issue("ERROR", "E13", rel, "content 아래 노트는 카테고리 폴더(01~04)에 있어야 합니다"))

        prose = FENCE.sub("", body)
        if CONVERSATION_TRACE.search(prose):
            issues.append(Issue("WARN", "W02", rel, "대화 흔적으로 보이는 표현이 있습니다"))
        if OVERCLAIM.search(prose):
            issues.append(Issue("WARN", "W03", rel, "수집/검증 완료를 단정하는 표현이 있습니다. registry의 확인 범위와 일치하는지 확인하세요"))
        if EMPTY_ROW.search(prose):
            issues.append(Issue("WARN", "W04", rel, "빈 표 행이 있습니다 (빈 껍데기 노트)"))

    for stem, n in inbound.items():
        if n == 0 and stem != "HOME":
            path = stems[stem][0]
            issues.append(Issue("WARN", "W01", str(path.relative_to(root)), "어느 노트에서도 링크되지 않은 고아 노트입니다"))
    return issues, len(notes), registry


def check_urls(registry):
    issues = []
    for sid, s in registry.items():
        url = s.get("url", "")
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "kb-validator/2"})
            with urllib.request.urlopen(req, timeout=20) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # noqa: BLE001
            issues.append(Issue("WARN", "W30", sid, f"URL 접속 실패: {e}"))
            continue
        if code in (401, 403, 405):
            continue   # 로그인/봇 차단: 도달 가능으로 간주
        if code >= 400:
            issues.append(Issue("WARN", "W30", sid, f"URL 응답 {code}: {url}"))
    return issues


def render_report(issues, n_notes, registry):
    errors = [i for i in issues if i.level == "ERROR"]
    warns = [i for i in issues if i.level == "WARN"]
    lines = ["# Knowledge Base Validation Report", "",
             f"- 노트 수: {n_notes}", f"- registry source 수: {len(registry)}",
             f"- ERROR: {len(errors)}  /  WARN: {len(warns)}",
             f"- 결과: {'FAILED' if errors else 'PASSED'}", ""]
    for title, group in (("ERROR", errors), ("WARN", warns)):
        if group:
            lines += [f"## {title}", "", "| 코드 | 위치 | 내용 |", "|---|---|---|"]
            for i in group:
                lines.append(f"| {i.code} | {i.path} | {i.message} |")
            lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--strict", action="store_true", help="WARN도 실패 처리")
    ap.add_argument("--report", help="Markdown 리포트 저장 경로")
    ap.add_argument("--json", action="store_true", help="JSON 출력")
    ap.add_argument("--check-urls", action="store_true", help="registry URL 도달성 점검(네트워크 필요)")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    issues, n, registry = validate(root)
    if args.check_urls:
        issues += check_urls(registry)
    errors = [i for i in issues if i.level == "ERROR"]
    warns = [i for i in issues if i.level == "WARN"]
    if args.report:
        Path(args.report).parent.mkdir(parents=True, exist_ok=True)
        Path(args.report).write_text(render_report(issues, n, registry), encoding="utf-8")
    if args.json:
        print(json.dumps([i.__dict__ for i in issues], ensure_ascii=False, indent=2))
    else:
        for i in issues:
            print(f"[{i.level}] {i.code} {i.path}: {i.message}")
        status = "FAILED" if errors or (args.strict and warns) else "OK"
        print(f"Knowledge Base validation {status}: {n} knowledge notes, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors or (args.strict and warns) else 0


if __name__ == "__main__":
    raise SystemExit(main())
