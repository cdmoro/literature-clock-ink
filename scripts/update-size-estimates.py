"""Refresh the measurements and per-language image counts used by the showcase."""
import csv
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import clock

measurements = {}
with (root / "image-size-benchmarks.csv").open(encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source):
        key = "|".join(row[name] for name in ("font", "background", "border", "display", "quality"))
        measurements[key] = int(row["bytes"])
# Measurements are stored every other quality level. Fill the in-between slider
# positions by interpolation so the display remains smooth and never falls back
# to the full-quality measurement.
for font in clock.config.FONTS:
    for background in clock.assets.BACKGROUNDS:
        for border in clock.assets.BORDERS:
            for quality in (3, 5, 7):
                low, high = quality - 1, quality + 1
                a = measurements[f"{font}|{background}|{border}|mono|{low}"]
                b = measurements[f"{font}|{background}|{border}|mono|{high}"]
                measurements[f"{font}|{background}|{border}|mono|{quality}"] = round((a + b) / 2)
counts = {locale: {"one": len(clock.times()), "all": sum(clock.variant_counts(locale))}
          for locale in clock.LOCALES}
target = root / "docs/.vitepress/theme/size-estimates.json"
target.write_text(json.dumps({"measurements": measurements, "counts": counts}, ensure_ascii=False,
                             separators=(",", ":")) + "\n", encoding="utf-8")
print(target)
