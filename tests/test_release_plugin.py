import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class ReleasePluginTests(unittest.TestCase):
    def test_standalone_plugin(self):
        version = (ROOT / "VERSION").read_text().strip()
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/build-release.py"),
                 "--plugin-only", "--out", folder],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            archive = Path(folder) / f"literatureclock-koplugin-v{version}.zip"
            with ZipFile(archive) as z:
                self.assertIn("literatureclock.koplugin/main.lua", z.namelist())
                self.assertIn("literatureclock.koplugin/_meta.lua", z.namelist())
                self.assertEqual(z.read("literatureclock.koplugin/VERSION").decode().strip(), version)
                self.assertIn("README.txt", z.namelist())
            checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
            self.assertEqual((Path(folder) / "SHA256SUMS").read_text().strip(),
                             f"{checksum}  {archive.name}")
            self.assertEqual(sorted(path.name for path in Path(folder).glob("*.zip")),
                             [archive.name])


if __name__ == "__main__":
    unittest.main()
