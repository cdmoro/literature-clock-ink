"""Prepare static downloads for the web designer before building the site."""
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import clock
from text_clock import export_catalogue
from PIL import Image

OUT = ROOT / "docs/public/clock-downloads"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    stale_plugin = OUT / "plugin"
    if stale_plugin.exists():
        shutil.rmtree(stale_plugin)
    for stale_file in [OUT / "plugin-files.json", *OUT.glob("literatureclock-koplugin-v*.zip")]:
        stale_file.unlink(missing_ok=True)
    for selection in ("one", "all"):
        (OUT / "data" / selection).mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        for locale in clock.LOCALES:
            export_catalogue(temp, [locale], quote_set="all")
            rows = json.loads((Path(temp) / (locale + ".json")).read_text(encoding="utf-8"))
            for selection in ("one", "all"):
                data = {minute: values[0] for minute, values in rows.items()} if selection == "one" else rows
                (OUT / "data" / selection / (locale + ".json")).write_text(
                    json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "index.json").write_text(json.dumps({
        "version": 1, "plugin_version": (ROOT / "VERSION").read_text().strip(),
        "locales": clock.LOCALE_NAMES,
    }, ensure_ascii=False), encoding="utf-8")
    masks = OUT / "masks"
    masks.mkdir(exist_ok=True)
    for path in (ROOT / "assets/textures").glob("*.png"):
        with Image.open(path) as image:
            alpha = image.getchannel("A") if "A" in image.getbands() else image.convert("L")
            if path.stem == "paper":
                alpha = alpha.resize((128, 128), Image.Resampling.LANCZOS)
            mask = Image.new("RGBA", alpha.size, "white")
            mask.putalpha(alpha)
            mask.save(masks / path.name, optimize=True)
if __name__ == "__main__":
    main()
