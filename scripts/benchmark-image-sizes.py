"""Measure representative optimized PNG sizes for the bundle estimator."""
import csv
import subprocess
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import clock
from PIL import Image
from src.render_pillow import render_job

root = Path(__file__).resolve().parents[1]
project = clock.config.load(root / "project.json", clock.LOCALES)
project = clock.override_languages(project, ["es-ES"], "single")
job_base = clock.make_job("es-ES", "12:00", Path("sample.png"), project)
rows = []
with tempfile.TemporaryDirectory() as temp:
    for font in clock.config.FONTS:
        for background in clock.assets.BACKGROUNDS:
            for border in clock.assets.BORDERS:
                for display in clock.config.DISPLAYS:
                    for quality in (1, 2, 4, 6, 8):
                        job = dict(job_base, path=str(Path(temp) / "sample.png"), design=dict(project["design"]))
                        job["design"].update(font=font, background_style=background, border=border,
                                             display=display, mono_quality=quality, custom_font=None)
                        render_job(job)
                        path = Path(job["path"])
                        with Image.open(path) as image:
                            output = image.convert("RGB") if display == "color" else image.convert("L")
                            if display == "mono" and quality < 8:
                                output = output.quantize(colors=1 << quality, method=Image.Quantize.FASTOCTREE,
                                                         dither=Image.Dither.NONE)
                            output.save(path, optimize=True)
                        rows.append(dict(font=font, background=background, border=border, display=display,
                                         quality=quality, bytes=path.stat().st_size))
with (root / "image-size-benchmarks.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)
print(f"Measured {len(rows)} optimized PNG combinations using the 12:00 es-ES sample.")
subprocess.run([sys.executable, str(root / "scripts/update-size-estimates.py")], check=True)
