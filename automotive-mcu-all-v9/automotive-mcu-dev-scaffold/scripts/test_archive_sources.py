import json, subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_file_url_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            pdf = d / "a.pdf"; pdf.write_bytes(b"%PDF-1.4\nhello")
            reg = d / "reg.yaml"
            reg.write_text(json.dumps({"sources": [{"id": "X-1", "title": "A doc", "official": True,
                                                    "source_type": "datasheet", "url": pdf.as_uri()}]}))
            out = d / "dev"
            r = subprocess.run([sys.executable, str(Path(__file__).parent / "archive_sources.py"),
                                "--registry", str(reg), "--out", str(out), "--only", "X-1"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("1건", r.stdout, r.stderr)
            arch = json.loads((out / "data/source-archive.yaml").read_text())
            self.assertEqual(arch["archives"][0]["id"], "X-1")
            self.assertEqual(len(arch["archives"][0]["sha256"]), 64)
            self.assertTrue((out / "registry-patch.json").exists())

if __name__ == "__main__":
    unittest.main()
