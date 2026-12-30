import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import clock


class AttributionLocalizationTests(unittest.TestCase):
    def test_localized_work_and_author(self):
        title, author = clock.localized_attribution("Pride and Prejudice", "Jane Austen", "es-ES")
        self.assertEqual((title, author), ("Orgullo y prejuicio", "Jane Austen"))
        self.assertEqual(clock.localized_attribution("Pride and Prejudice", "Jane Austen", "ja-JP"),
                         ("高慢と偏見", "ジェイン・オースティン"))

    def test_original_and_regional_fallback(self):
        self.assertEqual(clock.localized_attribution("Unknown", "Unknown", "es-ES"),
                         ("Unknown", "Unknown"))
        self.assertEqual(clock.localized_attribution("Pride and Prejudice", "Jane Austen", "en-US"),
                         ("Pride and Prejudice", "Jane Austen"))
        self.assertEqual(clock.localized_attribution("Pride and Prejudice", "Jane Austen", "pt-BR")[0],
                         "Orgulho e Preconceito")

    def test_catalogue_uses_localized_attribution(self):
        rows = clock.quote_variants("es-ES", True)
        self.assertTrue(any(item["title"] == "Orgullo y prejuicio"
                            for variants in rows.values() for item in variants))


if __name__ == "__main__":
    unittest.main()
