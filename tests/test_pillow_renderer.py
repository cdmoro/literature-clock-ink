import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

from PIL import Image, features

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.render_pillow import keep_highlight_together, render_job


class PillowRendererTests(unittest.TestCase):
    def test_short_highlights_stay_together(self):
        for value in ("la una", "9:42 p.m.", "las tres"):
            self.assertTrue(keep_highlight_together(value))
        for value in ("", "   ", "una expresión mucho más larga", "esta expresión es bastante larga"):
            self.assertFalse(keep_highlight_together(value))

    def job(self, path, locale="es-ES", quote="Era mediodía y la ciudad dormía."):
        return {
            "locale": locale, "localeName": locale, "time": "12:00",
            "quote": quote, "highlight": "mediodía", "title": "Libro",
            "author": "Autora", "path": str(path), "fallback": False,
            "design": {
                "width": 758, "height": 1024, "layout": "vertical",
                "font": "serif", "theme": "light", "display": "color",
                "colors": {"background": "#123456", "text": "#eeeeee"},
                "header": {"content": "time", "align": "center"},
                "attribution": {"style": "author_title", "align": "right"},
                "max_font_size": 120,
            },
        }

    def test_color_and_dimensions(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "frame.png"
            render_job(self.job(path))
            with Image.open(path) as image:
                self.assertEqual(image.size, (758, 1024))
                self.assertEqual(image.getpixel((0, 0)), (18, 52, 86))

    @unittest.skipUnless(
        features.check_feature("raqm") or (
            importlib.util.find_spec("bidi") and importlib.util.find_spec("arabic_reshaper")
        ), "Install requirements to test RTL rendering"
    )
    def test_rtl(self):
        with tempfile.TemporaryDirectory() as folder:
            for locale, quote in (("ar-AE", "كانت الساعة الثانية عشرة"), ("he-IL", "השעה הייתה שתים עשרה")):
                path = Path(folder) / (locale + ".png")
                render_job(self.job(path, locale, quote))
                with Image.open(path) as image:
                    self.assertEqual(image.size, (758, 1024))


if __name__ == "__main__":
    unittest.main()
