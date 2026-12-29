import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class KindlePlayerTests(unittest.TestCase):
    def test_rotation_and_missing_image(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "play.sh").write_text((ROOT / "kindle/play.sh").read_text())
            (root / "player.conf").write_text("rotate\nes-ES ja-JP el-GR\n")
            for locale in ("es-ES", "ja-JP", "el-GR"):
                (root / locale).mkdir()
            bin_dir = root / "bin"
            bin_dir.mkdir()
            for name, script in {
                "date": '#!/bin/sh\nprintf "%s\\n" "$TEST_TIME"\n',
                "eips": '#!/bin/sh\nprintf "%s\\n" "$2"\n'
            }.items():
                path = bin_dir / name
                path.write_text(script)
                path.chmod(0o755)
            env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ["PATH"])
            for stamp in ("0000", "0001", "1202", "2359"):
                index = (int(stamp[:2]) * 60 + int(stamp[2:])) % 3
                locale = ("es-ES", "ja-JP", "el-GR")[index]
                image = root / locale / (stamp + ".png")
                image.touch()
                result = subprocess.run(["sh", str(root / "play.sh"), "--once"],
                                        env=dict(env, TEST_TIME=stamp), capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), str(image))
            (root / "player.conf").write_text("single\nja-JP\n")
            missing = subprocess.run(["sh", str(root / "play.sh"), "--once"],
                                     env=dict(env, TEST_TIME="1202"), capture_output=True, text=True)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("Image unavailable", missing.stderr)

if __name__ == "__main__":
    unittest.main()
