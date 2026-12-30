from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stderr
from io import StringIO

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import design_assets as assets
import project_config
from src.render_pillow import render_job


class DesignAssetsTests(unittest.TestCase):
    def test_photo_and_decorations(self):
        import io
        data = io.BytesIO()
        Image.new("RGB", (80, 100), "red").save(data, format="PNG")
        with tempfile.TemporaryDirectory() as folder, patch.object(assets, "ASSETS", Path(folder)):
            key = assets.save_asset(data.getvalue(), "photo")
            self.assertTrue(assets.asset_path(key, "photo").is_file())
            path = Path(folder) / "frame.png"
            design = project_config.normalize_design({
                "background_photo": key, "border": "double", "display": "color"
            })
            render_job({"locale": "es-ES", "time": "12:00", "quote": "Mediodía",
                        "path": str(path), "design": design})
            with Image.open(path) as image:
                self.assertEqual(image.size, (758, 1024))
                self.assertTrue(all(240 <= c <= 255 for c in image.getpixel((0, 0))))

    def test_invalid_design(self):
        for design in ({"border": "wide"}, {"background_style": "unknown"},
                       {"background_photo": "missing"},
                       {"custom_font": {"source": "google", "value": "../font"}}):
            with self.assertRaises(ValueError):
                project_config.normalize_design(design)

    def test_shared_artwork(self):
        for name in (*assets.BACKGROUNDS[1:], "ornament", "deco"):
            with self.subTest(name=name):
                with Image.open(assets.TEXTURES / (name + ".png")) as image:
                    self.assertEqual(image.mode, "RGBA")
                    self.assertIsNotNone(image.getchannel("A").getbbox())
                mask = assets.texture_mask(name, 320, 480, name in ("ornament", "deco"))
                self.assertEqual(mask.size, (320, 480))
                self.assertIsNotNone(mask.getbbox())

    def test_paper_repeats_without_rescaling(self):
        mask = assets.texture_mask("paper", 1024, 700)
        self.assertEqual(mask.crop((0, 0, 512, 188)).tobytes(),
                         mask.crop((512, 512, 1024, 700)).tobytes())

    def test_artistic_background_and_border_render(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "art.png"
            design = project_config.normalize_design({"background_style": "botanical", "border": "ornament"})
            render_job({"locale": "es-ES", "time": "12:00", "quote": "Mediodía",
                        "path": str(path), "design": design})
            with Image.open(path) as image:
                self.assertEqual(image.size, (758, 1024))

    def test_missing_characters_only_warn(self):
        import clock
        project = project_config.normalize({
            "design": {"custom_font": {"source": "google", "value": "Special Elite"}},
            "languages": {"mode": "single", "locales": ["es-ES"]}
        }, clock.LOCALES)
        output = StringIO()
        with patch.object(clock, "font_missing", return_value=("ñ",)), redirect_stderr(output):
            clock.warn_font_coverage(project)
            job = clock.make_job("es-ES", "12:00", Path("frame.png"), project)
        self.assertIn("Warning", output.getvalue())
        self.assertEqual(job["design"]["custom_font"]["value"], "Special Elite")
        self.assertNotIn("fontFallback", job)

    def test_unicode_coverage(self):
        from src.render_pillow import font_for
        face = font_for("es-ES", "serif", 16)
        path = getattr(face, "path", None)
        if not path or not Path(path).is_file() or Path(path).suffix.lower() == ".ttc":
            self.skipTest("No standalone OpenType font available")
        self.assertEqual(assets.missing_chars(path, "Hola"), [])
        missing = next(chr(c) for c in range(0x1f300, 0x1faff) if c not in assets.coverage(str(path)))
        self.assertEqual(assets.missing_chars(path, missing), [missing])


if __name__ == "__main__":
    unittest.main()
