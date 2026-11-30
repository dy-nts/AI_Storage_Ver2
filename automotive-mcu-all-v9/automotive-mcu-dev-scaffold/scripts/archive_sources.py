#!/usr/bin/env python3
"""공개 PDF(datasheet/errata)를 내려받아 SHA-256을 기록한다. 표준 라이브러리만 사용."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ARCHIVE_TYPES = {"datasheet", "errata", "standard"}


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)


def fetch(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "kb-archive/1"})
    with urllib.request.urlopen(req, timeout=60) as r, dest.open("wb") as f:
        shutil.copyfileobj(r, f)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--registry", required=True, help="공개 저장소의 source-registry.yaml")
    ap.add_argument("--out", default=".", help="dev 저장소 루트")
    ap.add_argument("--only", nargs="*", help="처리할 source id (생략 시 공개 PDF 전체)")
    ap.add_argument("--add-local", nargs=2, metavar=("ID", "FILE"), help="수동으로 받은 파일 등록")
    args = ap.parse_args(argv)
    out = Path(args.out)
    (out / "sources").mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(parents=True, exist_ok=True)
    reg = {s["id"]: s for s in json.loads(Path(args.registry).read_text(encoding="utf-8"))["sources"]}
    arch_path = out / "data" / "source-archive.yaml"
    archive = json.loads(arch_path.read_text(encoding="utf-8")) if arch_path.exists() else {"version": 1, "archives": []}
    patch = []

    def record(sid: str, file: Path) -> None:
        digest = sha256_of(file)
        entry = {"id": sid, "file": f"sources/{file.name}", "sha256": digest, "bytes": file.stat().st_size,
                 "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "url": reg[sid]["url"]}
        archive["archives"] = [a for a in archive["archives"] if a["id"] != sid] + [entry]
        patch.append({"id": sid, "archive_status": "archived_in_dev", "sha256": digest})
        print(f"{sid}: {file.name} sha256={digest[:16]}... ({entry['bytes']} bytes)")

    if args.add_local:
        sid, src = args.add_local
        if sid not in reg:
            sys.exit(f"registry에 없는 id: {sid}")
        dest = out / "sources" / f"{sid}_{safe(Path(src).name)}"
        shutil.copyfile(src, dest)
        record(sid, dest)
    else:
        targets = [s for s in reg.values() if (args.only and s["id"] in args.only) or
                   (not args.only and s.get("official") and s.get("source_type") in ARCHIVE_TYPES
                    and str(s.get("url", "")).lower().split("?")[0].endswith(".pdf"))]
        for s in targets:
            dest = out / "sources" / f"{s['id']}_{safe(s['title'])}.pdf"
            try:
                fetch(s["url"], dest)
            except Exception as exc:  # noqa: BLE001
                print(f"{s['id']}: 실패 - {exc}", file=sys.stderr)
                continue
            if dest.read_bytes()[:5] != b"%PDF-":
                print(f"{s['id']}: PDF가 아닌 응답이라 삭제했습니다", file=sys.stderr)
                dest.unlink()
                continue
            record(s["id"], dest)
    arch_path.write_text(json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "registry-patch.json").write_text(json.dumps(patch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(patch)}건 기록. registry-patch.json을 공개 저장소 registry에 반영하세요.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
