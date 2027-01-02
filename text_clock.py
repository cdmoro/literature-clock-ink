#!/usr/bin/env python3
"""Export a renderer-independent literary clock text catalogue."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import clock


def export_catalogue(output, locales, mode="single", include_unsafe=False,
                     body_align="auto", attribution_align="right", quote_set="one", design=None):
    if not locales or len(set(locales)) != len(locales) or any(x not in clock.LOCALES for x in locales):
        raise ValueError("Idiomas inválidos o repetidos")
    if mode not in ("single", "rotate") or (mode == "single" and len(locales) != 1):
        raise ValueError("El modo single requiere un idioma")
    if body_align not in ("auto", "left", "center", "right") or attribution_align not in ("left", "center", "right"):
        raise ValueError("Alineación inválida")
    if quote_set not in ("one", "all"):
        raise ValueError("Selección de citas inválida")
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for locale in locales:
        variants = clock.quote_variants(locale, include_unsafe)
        minutes = {}
        for time in clock.times():
            rows = variants.get(time) or [clock.quote_at(locale, time, include_unsafe)]
            if quote_set == "one":
                rows = rows[:1]
            entries = []
            for row in rows:
                entry = {key: row[key] for key in ("quote", "title", "author", "highlight", "fallback")}
                match = re.search(re.escape(row["highlight"]), row["quote"], re.IGNORECASE) if row["highlight"] else None
                if match:
                    # Lua strings use byte offsets, starting at one.
                    entry["highlight_start"] = len(row["quote"][:match.start()].encode("utf-8")) + 1
                    entry["highlight_end"] = len(row["quote"][:match.end()].encode("utf-8"))
                entries.append(entry)
            minutes[time.replace(":", "")] = entries[0] if quote_set == "one" else entries
        (output / (locale + ".json")).write_text(
            json.dumps(minutes, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
        )
    design = design or {}
    background_file = output / "background.png"
    decorated = (design.get("background_style", "plain") != "plain"
                 or bool(design.get("background_photo"))
                 or design.get("border", "none") != "none")
    if decorated:
        from src.render_pillow import render_background
        landscape = design.get("layout") == "horizontal"
        width = design.get("width", 1024 if landscape else 758)
        height = design.get("height", 758 if landscape else 1024)
        render_background(design, width, height).save(background_file, optimize=True)
    elif background_file.exists():
        background_file.unlink()
    # Publish the manifest after the locale files and optional artwork are written.
    manifest = {
        "version": 1, "format": "text", "quote_set": quote_set, "mode": mode, "locales": locales,
        "names": {x: clock.LOCALE_NAMES.get(x, x) for x in locales},
        "presentation": {"body_align": body_align, "attribution_align": attribution_align},
        "design": design,
    }
    if decorated:
        manifest["background_image"] = "background.png"
    (output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def export_project(output, project, quote_set="one"):
    design = project["design"]
    export_catalogue(output, project["languages"]["locales"], project["languages"]["mode"],
                     project["include_unsafe"], design["body_align"],
                     design["attribution"]["align"], quote_set, design)


def generate_text(project, out, overwrite=False, clock_name=None, quote_set="one"):
    import shutil
    out = clock.image_output(out)
    assets = out / "LiteratureClock"
    if clock_name is not None:
        assets = assets / "clocks" / clock.clock_folder_name(clock_name)
    if (assets / "player.conf").exists():
        raise ValueError("La carpeta contiene un reloj de imágenes. Elegí otra salida.")
    manifest = assets / "manifest.json"
    if manifest.exists():
        previous = json.loads(manifest.read_text(encoding="utf-8"))
        if not overwrite:
            raise ValueError("La carpeta ya contiene un reloj. Elegí otra salida o usá --overwrite.")
        if previous.get("format") != "text":
            raise ValueError("La carpeta contiene otro formato de reloj.")
    export_project(assets, project, quote_set)
    clock.copy_koreader_plugin(out / "literatureclock.koplugin")
    shutil.copyfile(clock.ROOT / "kindle/instructions.txt", out / "instructions.txt")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Directorio del catálogo")
    parser.add_argument("--locales", nargs="+", default=["es-ES"])
    parser.add_argument("--mode", choices=["single", "rotate"], default="single")
    parser.add_argument("--include-unsafe", action="store_true")
    parser.add_argument("--body-align", choices=["auto", "left", "center", "right"], default="auto")
    parser.add_argument("--attribution-align", choices=["left", "center", "right"], default="right")
    parser.add_argument("--quotes", choices=["one", "all"], default="one")
    args = parser.parse_args()
    try:
        export_catalogue(args.output, args.locales, args.mode, args.include_unsafe,
                         args.body_align, args.attribution_align, args.quotes)
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
