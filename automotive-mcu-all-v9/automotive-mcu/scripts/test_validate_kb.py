import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import validate_kb as v  # noqa: E402

REG = {"version": 1, "sources": [
    {"id": "S-OFF", "title": "off", "organization": "o", "source_type": "datasheet", "url": "https://x.example/a.pdf",
     "official": True, "evidence_level": "Confirmed", "last_verified": "2026-11-01", "review_status": "ok", "archive_status": "archived"},
    {"id": "S-UNV", "title": "unv", "organization": "o", "source_type": "x", "url": "https://x.example/b",
     "official": True, "evidence_level": "Unverified", "last_verified": "2026-11-01", "review_status": "ok", "archive_status": "archived"},
]}


def fm(**kw):
    base = {"title": "T", "type": "reference", "status": "active", "evidence_level": "Confirmed",
            "source_ids": "[S-OFF]", "last_verified": "2026-11-01", "category": "mcu-driver-develop"}
    base.update(kw)
    return "---\n" + "\n".join(f"{k}: {val}" for k, val in base.items() if val is not None) + "\n---\n"


class KB(unittest.TestCase):
    def make(self, files):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        root = Path(d.name)
        (root / "data").mkdir()
        (root / "data/source-registry.yaml").write_text(json.dumps(REG), encoding="utf-8")
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        return root

    def codes(self, files):
        issues, _, _ = v.validate(self.make(files))
        return {i.code for i in issues}

    HOME = fm(type="hub", evidence_level="Inferred", source_ids=None, last_verified=None, category=None) + "[[Good]]\n"

    def test_clean(self):
        c = self.codes({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm(id="A") + "# ok\n"})
        self.assertNotIn("E05", c); self.assertFalse({x for x in c if x.startswith("E")})

    def test_unknown_source_and_overrated(self):
        c = self.codes({"HOME.md": self.HOME + "[[B]]", "content/01-MCU-Driver-Develop/Good.md": fm(source_ids="[S-NOPE]") + "x",
                        "content/01-MCU-Driver-Develop/B.md": fm(source_ids="[S-UNV]") + "x"})
        self.assertIn("E07", c); self.assertIn("E09", c)

    def test_confirmed_needs_sources_and_date(self):
        c = self.codes({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm(source_ids=None, last_verified=None) + "x"})
        self.assertIn("E08", c); self.assertIn("E11", c)

    def test_broken_link_dup_id_category(self):
        c = self.codes({"HOME.md": self.HOME + "[[Nope]]", "content/01-MCU-Driver-Develop/Good.md": fm(id="A", category="etc") + "x",
                        "content/04-ETC/Other.md": fm(id="A", category="etc") + "x"})
        self.assertIn("E05", c); self.assertIn("E04", c); self.assertIn("E13", c)

    def test_confidentiality(self):
        c = self.codes({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm(confidentiality="internal") + "x"})
        self.assertIn("E14", c)

    def test_bad_enum_and_date(self):
        c = self.codes({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm(status="done", last_verified="2026/11/01") + "x"})
        self.assertIn("E03", c); self.assertIn("E10", c)

    def test_aspice_rules(self):
        bad = fm(category="a-spice", type="process") + "# x\n"
        good = fm(category="a-spice", type="process", aspice_version="4.0", process_ids="[SWE.1]", evidence_level="Reported",
                  source_ids="[S-OFF]") + "## 근거\n- a\n## 검증 상태\n- b\n"
        c = self.codes({"HOME.md": self.HOME + "[[X]]", "content/02-A-SPICE/Good.md": bad, "content/02-A-SPICE/X.md": good})
        self.assertIn("E31", c); self.assertIn("E32", c)
        issues, _, _ = v.validate(self.make({"HOME.md": self.HOME + "[[X]]", "content/02-A-SPICE/Good.md": good.replace("Reported", "Reported"),
                                             "content/02-A-SPICE/X.md": good.replace("Reported", "Reported")}))
        self.assertFalse([i for i in issues if i.code in ("E30", "E31", "E32")])

    def test_swissue_rules(self):
        bad = fm(category="sw-issues", type="issue", evidence_level="Supported") + "# x\n"
        c = self.codes({"HOME.md": self.HOME, "content/03-Automotive-SW-Issues/Good.md": bad})
        self.assertTrue({"E40", "E41", "E42", "E43"} <= c)
        weak = fm(category="sw-issues", type="issue", evidence_level="Reported", source_ids="[S-UNV]", applies_to="[X]",
                  issue_status="open", reproduced="false") + "## 증상\n## 원인\n## 해결·우회\n## 재현·검증\n"
        self.assertNotIn("E44", self.codes({"HOME.md": self.HOME, "content/03-Automotive-SW-Issues/Good.md": weak}))
        strong = weak.replace("Reported", "Supported").replace("S-UNV", "S-UNV")
        self.assertIn("E44", self.codes({"HOME.md": self.HOME, "content/03-Automotive-SW-Issues/Good.md":
                                         strong.replace("source_ids: [S-UNV]", "source_ids: []")}))

    def test_warnings(self):
        c = self.codes({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm() + "질문의 내용. 수집을 완료했습니다.\n|  |  |\n",
                        "content/04-ETC/Orphan.md": fm(category="etc") + "x"})
        self.assertTrue({"W01", "W02", "W03", "W04"} <= c)

    def test_private_path(self):
        root = self.make({"HOME.md": self.HOME, "content/01-MCU-Driver-Develop/Good.md": fm() + "x"})
        (root / "sources").mkdir()
        issues, _, _ = v.validate(root)
        self.assertIn("E06", {i.code for i in issues})


if __name__ == "__main__":
    unittest.main()
