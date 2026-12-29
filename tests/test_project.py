import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import clock
import project_config as config

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.project = config.load(clock.ROOT / "project.json", clock.LOCALES)

    def test_default_and_rotation(self):
        self.assertEqual(self.project["design"]["width"], 758)
        self.assertEqual(clock.choose_locale("10:00", ["es-ES"], "single"), "es-ES")
        selected = ["es-ES", "ja-JP", "el-GR"]
        self.assertEqual([clock.choose_locale(t, selected, "rotate")
                          for t in ["10:00", "10:01", "10:02"]], selected)

    def test_invalid_configs(self):
        for change in [
            lambda p: p["design"].update(width=1200),
            lambda p: p["design"]["header"].update(content="unknown"),
            lambda p: p["design"].update(highlight=.8),
            lambda p: p["design"].update(font="unknown"),
            lambda p: p["design"].update(theme="unknown"),
            lambda p: p["design"].update(display="unknown"),
            lambda p: p["design"]["colors"].update(text="red"),
            lambda p: p["languages"].update(locales=["missing"]),
            lambda p: p["languages"].update(locales=["es-ES", "ja-JP"]),
            lambda p: p["languages"].update(mode="rotate", locales=["es-ES", "es-ES"])
        ]:
            p = copy.deepcopy(self.project)
            change(p)
            with self.assertRaises(ValueError):
                config.normalize(p, clock.LOCALES)

    def test_layout_and_header_independent(self):
        p = copy.deepcopy(self.project)
        p["design"].update(layout="horizontal", width=1024, height=758)
        p["design"]["header"]["content"] = "none"
        p["design"]["attribution"]["style"] = "none"
        p = config.normalize(p, clock.LOCALES)
        job = clock.make_job("es-ES", "12:00", Path("sample.png"), p)
        self.assertEqual(job["design"]["width"], 1024)
        self.assertEqual(job["design"]["header"]["content"], "none")

    def test_font_and_theme_affect_output_identity(self):
        other = copy.deepcopy(self.project)
        other["design"].update(font="monospace", theme="dark")
        other = config.normalize(other, clock.LOCALES)
        self.assertNotEqual(clock.identity(self.project), clock.identity(other))
        self.assertEqual(clock.make_job("es-ES", "12:00", Path("x"), other)["design"]["theme"], "dark")

    def test_palette_normalization(self):
        p = copy.deepcopy(self.project)
        p["design"].update(display="color", colors={"text": "#ABCDEF", "background": "#123456"})
        normalized = config.normalize(p, clock.LOCALES)
        self.assertEqual(normalized["design"]["colors"]["text"], "#abcdef")
        self.assertIsNone(normalized["design"]["colors"]["highlight"])
        self.assertNotEqual(clock.identity(p), clock.identity(self.project))

    def test_header_template_separator(self):
        p = copy.deepcopy(self.project)
        p["design"]["header"].update(content="text", text="Reloj || {{time}} · {{language}}")
        config.normalize(p, clock.LOCALES)
        p["design"]["header"]["text"] = "A || B || C"
        with self.assertRaises(ValueError):
            config.normalize(p, clock.LOCALES)

    def test_missing_quote(self):
        self.assertTrue(clock.quote_at("es-ES", "10:28")["fallback"])
        self.assertEqual(clock.quote_at("es-ES", "10:28")["quote"], "10:28")

    def test_manifest_and_resume(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            def fake_render(jobs):
                for job in jobs:
                    Path(job["path"]).touch()
            with patch.object(clock, "IMAGE_ROOT", folder), patch.object(clock, "render", side_effect=fake_render):
                clock.generate(self.project, folder)
            assets = folder / "LiteraryClock"
            manifest = json.loads((assets / "manifest.json").read_text())
            self.assertEqual((assets / "player.conf").read_text(), "single\nes-ES\n")
            self.assertTrue((assets / "play.sh").is_file())
            plugin = folder / "literaryclock.koplugin"
            self.assertTrue((plugin / "_meta.lua").is_file())
            self.assertTrue((plugin / "main.lua").is_file())
            self.assertIn("/mnt/us/koreader/plugins/literaryclock.koplugin/",
                          (folder / "instructions.txt").read_text())
            self.assertFalse((assets / "koreader").exists())
            self.assertFalse((assets / "literaryclock.koplugin").exists())
            self.assertEqual(manifest["languages"]["locales"], ["es-ES"])
            self.assertEqual(len(list((assets / "es-ES").glob("*.png"))), 1440)
            with patch.object(clock, "IMAGE_ROOT", folder), patch.object(clock, "render") as render:
                clock.generate(self.project, folder)
                render.assert_not_called()
            other = copy.deepcopy(self.project)
            other["design"]["header"]["content"] = "none"
            with patch.object(clock, "IMAGE_ROOT", folder), self.assertRaises(ValueError):
                clock.generate(other, folder)

    def test_device_profiles(self):
        for profile in clock.DEVICES.values():
            self.assertTrue(200 <= profile["width"] < profile["height"] <= 4096)
        self.assertEqual(clock.DEVICES["kobo-libra-colour"]["width"], 1264)

    def test_descriptive_output_name(self):
        folder = clock.default_output(self.project)
        self.assertTrue(folder.name.startswith("literary-clock-vertical-light-serif-es-ES-"))
        other = copy.deepcopy(self.project)
        other["languages"] = {"mode": "rotate", "locales": ["es-ES", "ja-JP"]}
        self.assertIn("es-ES_ja-JP", clock.default_output(other).name)

    def test_image_output_is_confined(self):
        base = clock.IMAGE_ROOT.resolve()
        self.assertEqual(clock.image_output("demo"), base / "demo")
        self.assertEqual(clock.image_output("images/demo"), base / "demo")
        self.assertEqual(clock.image_output(base / "demo"), base / "demo")
        for path in ("../outside", "images/../outside", base.parent / "outside"):
            with self.assertRaises(ValueError):
                clock.image_output(path)

    def test_examples(self):
        for path in (clock.ROOT / "examples").glob("*.json"):
            config.load(path, clock.LOCALES)

if __name__ == "__main__":
    unittest.main()
