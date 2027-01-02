import importlib.util
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("export_text_clock", ROOT / "scripts/export-text-clock.py")
exporter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exporter)


class TextCatalogueTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("luajit") or shutil.which("lua"), "Lua interpreter unavailable")
    def test_runtime_language_selection(self):
        lua = shutil.which("luajit") or shutil.which("lua")
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "en-US.json").write_text("{}")
            subprocess.run([lua, "tests/text_catalogue_spec.lua", folder], cwd=ROOT, check=True)

    def test_static_decoration(self):
        from PIL import Image
        from src.render_pillow import render_background
        design = {"width": 160, "height": 220, "border": "double",
                  "background_style": "plain", "colors": {"background": "#ffffff", "text": "#000000"}}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            exporter.export_catalogue(root, ["es-ES"], design=design)
            manifest = json.loads((root / "manifest.json").read_text())
            self.assertEqual(manifest["background_image"], "background.png")
            with Image.open(root / "background.png") as image:
                self.assertEqual(image.size, (160, 220))
                self.assertEqual(image.tobytes(), render_background(design, 160, 220).tobytes())
                self.assertNotEqual(image.getpixel((0, 0)), image.getpixel((6, 6)))
            exporter.export_catalogue(root, ["es-ES"])
            self.assertFalse((root / "background.png").exists())
            self.assertNotIn("background_image", json.loads((root / "manifest.json").read_text()))

    def test_release_text_package(self):
        release = runpy.run_path(str(ROOT / "scripts/build-release.py"))
        project = exporter.clock.config.load(ROOT / "releases/basic.json", exporter.clock.LOCALES)
        with tempfile.TemporaryDirectory() as folder:
            archive = release["build_text_package"](Path(folder), "1.2.3", project, "es-ES")
            with ZipFile(archive) as z:
                prefix = "LiteratureClock/clocks/es-ES/"
                self.assertIn(prefix + "manifest.json", z.namelist())
                self.assertIn(prefix + "es-ES.json", z.namelist())
                self.assertFalse(any(name.endswith(".png") for name in z.namelist()))
                manifest = json.loads(z.read(prefix + "manifest.json"))
                self.assertEqual(manifest["locales"], ["es-ES"])
                self.assertEqual(manifest["quote_set"], "one")

    def test_compact_project_preserves_design(self):
        project = exporter.clock.config.load(ROOT / "releases/basic.json", exporter.clock.LOCALES)
        project["languages"] = {"mode": "single", "locales": ["es-ES"]}
        project["design"]["header"]["content"] = "time_language"
        project["design"]["attribution"]["style"] = "author"
        with tempfile.TemporaryDirectory() as folder:
            exporter.export_project(folder, project, "one")
            root = Path(folder)
            manifest = json.loads((root / "manifest.json").read_text())
            self.assertEqual(manifest["format"], "text")
            self.assertEqual(manifest["quote_set"], "one")
            self.assertEqual(manifest["design"]["header"]["content"], "time_language")
            self.assertEqual(manifest["design"]["attribution"]["style"], "author")
            data = json.loads((root / "es-ES.json").read_text())
            self.assertEqual(len(data), 1440)
            for time in exporter.clock.times():
                self.assertEqual(data[time.replace(":", "")]["quote"],
                                 exporter.clock.quote_at("es-ES", time)["quote"])

    def test_export_matches_project_selection(self):
        with tempfile.TemporaryDirectory() as folder:
            exporter.export_catalogue(folder, ["es-ES", "en-US"], "rotate", quote_set="all")
            root = Path(folder)
            manifest = json.loads((root / "manifest.json").read_text())
            self.assertEqual(manifest["locales"], ["es-ES", "en-US"])
            self.assertEqual(manifest["mode"], "rotate")
            for locale in manifest["locales"]:
                data = json.loads((root / (locale + ".json")).read_text())
                self.assertEqual(len(data), 1440)
                for time in exporter.clock.times():
                    rows = data[time.replace(":", "")]
                    expected = exporter.clock.quote_at(locale, time)
                    self.assertEqual(rows[0]["quote"], expected["quote"])
                    self.assertEqual(rows[0]["author"], expected["author"])
                    self.assertTrue(rows)
                variants = exporter.clock.quote_variants(locale)
                for time, rows in variants.items():
                    self.assertEqual(len(data[time.replace(":", "")]), len(rows))
                for rows in data.values():
                    for row in rows:
                        if "highlight_start" in row:
                            encoded = row["quote"].encode("utf-8")
                            term = encoded[row["highlight_start"] - 1:row["highlight_end"]].decode("utf-8")
                            self.assertEqual(term.casefold(), row["highlight"].casefold())

    def test_invalid_configuration(self):
        with tempfile.TemporaryDirectory() as folder:
            for locales, mode in [([], "single"), (["xx"], "single"),
                                  (["es-ES", "es-ES"], "rotate"),
                                  (["es-ES", "en-US"], "single")]:
                with self.assertRaises(ValueError):
                    exporter.export_catalogue(folder, locales, mode)
            self.assertFalse((Path(folder) / "manifest.json").exists())


if __name__ == "__main__":
    unittest.main()
