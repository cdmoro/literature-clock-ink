"""Compare paper tile repeat sizes on the same reference clock frame."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import clock
import design_assets as assets
from PIL import Image
from src.render_pillow import render_job

root = Path(__file__).resolve().parents[1]
project = clock.config.load(root / "project.json", clock.LOCALES)
project = clock.override_languages(project, ["es-ES"], "single")
job_base = clock.make_job("es-ES", "12:00", Path("sample.png"), project)
rows = []
production_tile_size = assets.PAPER_TILE_SIZE
with tempfile.TemporaryDirectory() as temp:
    for tile_size in (512, 256, 128, 64):
        assets.PAPER_TILE_SIZE = tile_size
        assets.texture_mask.cache_clear()
        for border in assets.BORDERS:
            for display, quality in (("mono", 1), ("mono", 4), ("mono", 8), ("color", 8)):
                job = dict(job_base, path=str(Path(temp) / "sample.png"), design=dict(project["design"]))
                job["design"].update(background_style="paper", border=border, display=display,
                                     mono_quality=quality, custom_font=None)
                render_job(job)
                path = Path(job["path"])
                with Image.open(path) as image:
                    output = image.convert("RGB") if display == "color" else image.convert("L")
                    if display == "mono" and quality < 8:
                        output = output.quantize(colors=1 << quality, method=Image.Quantize.FASTOCTREE,
                                                 dither=Image.Dither.NONE)
                    output.save(path, optimize=True)
                rows.append(dict(tile=tile_size, border=border, display=display, quality=quality,
                                 bytes=path.stat().st_size))
with (root / "paper-tile-comparison.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)

# The bundle estimator uses the production tile size, so refresh only paper rows.
assets.PAPER_TILE_SIZE = production_tile_size
assets.texture_mask.cache_clear()
bench = root / "image-size-benchmarks.csv"
all_rows = list(csv.DictReader(bench.open(encoding="utf-8")))
keep = [r for r in all_rows if r["background"] != "paper"]
for font in clock.config.FONTS:
    for border in assets.BORDERS:
        for display in clock.config.DISPLAYS:
            for quality in (1, 2, 4, 6, 8):
                # The renderer changes font and border output; measure each production combination.
                job = dict(job_base, path=str(Path(tempfile.gettempdir()) / "paper-sample.png"), design=dict(project["design"]))
                job["design"].update(font=font, background_style="paper", border=border, display=display,
                                     mono_quality=quality, custom_font=None)
                render_job(job)
                path = Path(job["path"])
                with Image.open(path) as image:
                    output = image.convert("RGB") if display == "color" else image.convert("L")
                    if display == "mono" and quality < 8:
                        output = output.quantize(colors=1 << quality, method=Image.Quantize.FASTOCTREE,
                                                 dither=Image.Dither.NONE)
                    output.save(path, optimize=True)
                keep.append(dict(font=font, background="paper", border=border, display=display,
                                 quality=quality, bytes=path.stat().st_size))
with bench.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keep[0].keys())
    writer.writeheader(); writer.writerows(keep)
print("Measured 80 paper tile and border variants; refreshed the full estimator table.")
subprocess.run([sys.executable, str(root / "scripts/update-size-estimates.py")], check=True)
