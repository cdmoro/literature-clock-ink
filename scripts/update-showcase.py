"""Refresh the small quote set used by the static documentation showcase."""
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import clock

samples = {t: {locale: clock.quote_at(locale, t) for locale in clock.LOCALES}
           for t in ("12:00",)}
target = root / "docs/.vitepress/theme/samples.json"
target.write_text(json.dumps(samples, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(target)
