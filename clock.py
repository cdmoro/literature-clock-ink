#!/usr/bin/env python3
"""Generate literary clock images, catalogues and a local preview."""
import argparse
import csv
from functools import lru_cache
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sys
import time

from PIL import Image
import project_config as config
import design_assets as assets

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
IMAGE_ROOT = ROOT / "images"
DEVICES = json.loads((ROOT / "device-profiles.json").read_text(encoding="utf-8"))
LOCALE_NAMES = json.loads((ROOT / "locale-names.json").read_text(encoding="utf-8"))
LOCALES = sorted(p.name[7:-4] for p in (ROOT / "quotes").glob("quotes.*.csv"))
FOOTER_STYLES = ("inline", "stacked", "centered", "split", "reference", "reference-landscape")
INCLUDE_UNSAFE = False

def terminal_style(text, code):
    """Apply ANSI styling only when stdout is a colour-capable terminal."""
    if sys.stdout.isatty() and not os.environ.get("NO_COLOR"):
        return f"\033[{code}m{text}\033[0m"
    return text

def clean_text(value):
    value = html.unescape(value or "")
    value = re.sub(r"</?(?:br|p|i|b|em|strong)\b[^>]*>", " ", value, flags=re.I)
    return " ".join(value.split())

@lru_cache(maxsize=1)
def attribution_localizations():
    return json.loads((ROOT / "quotes" / "attribution-localizations.json").read_text(encoding="utf-8"))

def localized_attribution(title, author, locale):
    """Resolve works using the original author and title before translating either."""
    data = attribution_localizations()
    # Brazilian entries take precedence over the Portuguese edition when available.
    candidates = (locale, "pt-PT") if locale == "pt-BR" else (locale,)

    def localized(values, original):
        for candidate in candidates:
            value = values.get(candidate)
            if isinstance(value, dict):
                value = value.get("value")
            if isinstance(value, str) and value.strip():
                return clean_text(value)
        return original

    works = data.get("works", {}).get(author, {})
    return (localized(works.get(title, {}), title),
            localized(data.get("authors", {}).get(author, {}), author))

@lru_cache(maxsize=None)
def quote_variants(locale, include_unsafe=False):
    if locale not in LOCALES:
        raise ValueError("Idioma desconocido: " + locale)
    result = {}
    with (ROOT / "quotes" / f"quotes.{locale}.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter="|"):
            if row.get("Draft", "").lower() == "true":
                continue
            if not include_unsafe and row.get("SFW", "").lower() in {"false", "nsfw"}:
                continue
            time = row.get("Time", "")
            if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", time):
                continue
            quote = clean_text(row.get("Quote"))
            highlight = clean_text(row.get("Quote time"))
            if not quote:
                continue
            rank = (not bool(highlight and highlight.casefold() in quote.casefold()),
                    max(0, len(quote) - 300), abs(len(quote) - 180), row.get("Id", ""))
            title, author = localized_attribution(clean_text(row.get("Title")),
                                                  clean_text(row.get("Author")), locale)
            item = dict(locale=locale, time=time, quote=quote, highlight=highlight,
                        title=title, author=author, fallback=False)
            result.setdefault(time, []).append((rank, item))
    return {t: [item for _, item in sorted(rows, key=lambda pair: pair[0])]
            for t, rows in result.items()}

@lru_cache(maxsize=None)
def catalogue(locale, include_unsafe=False):
    """Preferred quote per minute, used by the preview."""
    return {t: rows[0] for t, rows in quote_variants(locale, include_unsafe).items()}

@lru_cache(maxsize=1)
def fallback_strings():
    return json.loads((ROOT / "fallback-quotes.json").read_text(encoding="utf-8"))

def times():
    return [f"{i//60:02}:{i%60:02}" for i in range(1440)]

def choose_locale(time, selected, mode):
    if time not in times() or not selected or any(x not in LOCALES for x in selected):
        raise ValueError("Hora o idiomas inválidos")
    if mode == "single":
        return selected[0]
    if mode != "rotate":
        raise ValueError("Modo inválido")
    hour, minute = map(int, time.split(":"))
    return selected[(hour * 60 + minute) % len(selected)]

def quote_at(locale, time, include_unsafe=False, variant=0):
    if time not in times():
        raise ValueError("Hora inválida")
    rows = quote_variants(locale, include_unsafe).get(time)
    if rows:
        return rows[variant]
    if variant != 0:
        raise IndexError("Variante inexistente")
    prefix, suffix, title = fallback_strings().get(locale, fallback_strings()["en-US"])
    code = time.replace(":", "")
    return dict(locale=locale, time=time, quote=prefix + code + suffix, highlight=code,
                title="1995–2022", author=title, fallback=True)

def image_name(time, variant=0):
    return time.replace(":", "") + f"-{variant + 1}.png"

@lru_cache(maxsize=None)
def locale_sample(locale, include_unsafe=False):
    return " ".join(str(item.get(key, "")) for rows in quote_variants(locale, include_unsafe).values()
                    for item in rows
                    for key in ("quote", "title", "author")) + " " + LOCALE_NAMES.get(locale, locale)


@lru_cache(maxsize=512)
def _font_missing(source, value, locale, include_unsafe, header, attribution=True):
    path = assets.resolve_font({"source": source, "value": value})
    fields = ("quote", "title", "author") if attribution else ("quote",)
    sample = " ".join(str(item.get(field, "")) for rows in quote_variants(locale, include_unsafe).values()
                      for item in rows for field in fields)
    sample += "".join(fallback_strings().get(locale, fallback_strings()["en-US"]))
    return tuple(assets.missing_chars(path, sample + header))


def font_missing(spec, locale, include_unsafe=False, header="", attribution=True):
    return _font_missing(spec["source"], spec["value"], locale, include_unsafe, header, attribution) if spec else ()


def make_job(locale, time, path, project, legacy_style=None, variant=0):
    item = quote_at(locale, time, project["include_unsafe"], variant)
    return dict(item, localeName=LOCALE_NAMES.get(locale, locale), path=str(path.resolve()), footerStyle=legacy_style or "project",
                **({} if legacy_style else {"design": project["design"]}))

def warn_font_coverage(project, legacy_style=None):
    """Report missing characters without changing the selected font."""
    import sys
    design = project["design"]
    spec = design.get("custom_font")
    if not spec or legacy_style:
        return
    header = design["header"]
    header_sample = header["text"] if header["content"] == "text" else ""
    attribution = design["attribution"]["style"] != "none"
    for locale in project["languages"]["locales"]:
        extra = header_sample
        if header["content"] in ("language", "time_language"):
            extra += LOCALE_NAMES.get(locale, locale)
        missing = font_missing(spec, locale, project["include_unsafe"], extra, attribution)
        if missing:
            fields = ("quote", "title", "author") if attribution else ("quote",)
            examples = {}
            for time, item in catalogue(locale, project["include_unsafe"]).items():
                for field in fields:
                    for char in missing:
                        if char in item.get(field, ""):
                            examples.setdefault(char, f"{time} {field}")
                if len(examples) == len(missing):
                    break
            details = ", ".join(f"{char!r} ({examples.get(char, 'header')})" for char in missing[:12])
            print(f"Warning: selected font lacks {len(missing)} character(s) for {locale}: {details}. "
                  "The selected font will still be used.", file=sys.stderr)


def render(jobs):
    if not jobs:
        return
    from src.render_pillow import render_job
    for job in jobs:
        render_job(job)
        path = Path(job["path"])
        with Image.open(path) as image:
            if job.get("design", {}).get("display") == "color":
                output = image.convert("RGB")
            else:
                grayscale = image.convert("L")
                quality = job.get("design", {}).get("mono_quality", 8)
                if quality < 8:
                    # Quantize without dithering to avoid speckled text edges.
                    output = grayscale.quantize(
                        colors=1 << quality,
                        method=Image.Quantize.FASTOCTREE,
                        dither=Image.Dither.NONE)
                else:
                    output = grayscale
            output.save(path, optimize=True)

@lru_cache(maxsize=1)
def source_fingerprint():
    digest = hashlib.sha256()
    sources = [ROOT / "clock.py", ROOT / "project_config.py", ROOT / "design_assets.py", ROOT / "src/render_pillow.py", ROOT / "locale-names.json", ROOT / "fallback-quotes.json", ROOT / "quotes/attribution-localizations.json", ROOT / "device-profiles.json", ROOT / "kindle/play.sh", ROOT / "VERSION"]
    sources.extend(sorted((ROOT / "assets/textures").glob("*.png")))
    sources.extend(sorted((ROOT / "kindle/koreader").rglob("*.lua")))
    sources.extend(sorted((ROOT / "quotes").glob("quotes.*.csv")))
    for path in sources:
        digest.update(path.name.encode())
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(chunk)
    return digest.hexdigest()

def identity(project, legacy_style=None):
    content = config.fingerprint(project) + source_fingerprint() + (legacy_style or "")
    return hashlib.sha256(content.encode()).hexdigest()[:12]

def image_output(path):
    """Resolve image destinations under images/, including user-supplied paths."""
    base = IMAGE_ROOT.resolve()
    path = Path(path)
    if path.is_absolute():
        destination = path.resolve()
    elif path.parts and path.parts[0] == "images":
        destination = base.joinpath(*path.parts[1:]).resolve()
    else:
        destination = (base / path).resolve()
    if not destination.is_relative_to(base):
        raise ValueError("La salida de imágenes debe estar dentro de images/.")
    return destination

def default_output(project, legacy_style=None):
    design = project["design"]
    locales = project["languages"]["locales"]
    language = "_".join(locales) if len(locales) <= 3 else f"multi-{len(locales)}"
    layout = ("horizontal" if legacy_style == "reference-landscape" else "vertical") if legacy_style else design["layout"]
    appearance = "custom" if any(design["colors"].values()) else design["theme"]
    dimensions = [] if (design["width"], design["height"]) in config.LAYOUTS.values() else [f'{design["width"]}x{design["height"]}']
    parts = [project["name"], layout, *dimensions, appearance, design["font"], language, identity(project, legacy_style)]
    return image_output("-".join(parts))

def generation_output(path, project, legacy_style=None):
    """Keep CLI generation in a collection directory under images/."""
    if path is None:
        return default_output(project, legacy_style)
    destination = image_output(path)
    if destination == IMAGE_ROOT.resolve():
        destination = default_output(project, legacy_style)
        print(f"Aviso: images/ es la carpeta raíz. Se usará {destination}.", file=sys.stderr)
    return destination


def manifest(project, legacy_style=None):
    design = project["design"]
    if legacy_style:
        dims = (1024, 758) if legacy_style == "reference-landscape" else (758, 1024)
    else:
        dims = (design["width"], design["height"])
    return {"version": 2, "fingerprint": identity(project, legacy_style),
            "width": dims[0], "height": dims[1], "languages": project["languages"],
            "display": design["display"] if not legacy_style else "mono",
            "pattern": "{locale}/{HHMM}-{variant}.png", "counts": "{locale}/counts.txt",
            "project": project, "legacy_style": legacy_style}

def copy_koreader_plugin(destination):
    import shutil
    shutil.copytree(ROOT / "kindle/koreader/literatureclock.koplugin",
                    destination, dirs_exist_ok=True)
    shutil.copyfile(ROOT / "VERSION", destination / "VERSION")

def clock_folder_name(name):
    """Validate a clock directory name before using it in the output tree."""
    if not isinstance(name, str) or not 1 <= len(name) <= 80 or not re.fullmatch(r"[\w -]+", name) or not any(c.isalnum() for c in name):
        raise ValueError("El nombre del reloj debe contener letras o números y puede usar espacios, guiones y guiones bajos.")
    return name


def generate(project, out, overwrite=False, legacy_style=None, clock_name=None, image_set="one"):
    warn_font_coverage(project, legacy_style)
    out = image_output(out)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists() or (out / "player.conf").exists():
        raise ValueError("La carpeta usa la estructura anterior. Elegí otra carpeta con --out para conservarla.")
    assets = out / "LiteratureClock"
    if clock_name is not None:
        assets = assets / "clocks" / clock_folder_name(clock_name)
    assets.mkdir(parents=True, exist_ok=True)
    info = manifest(project, legacy_style)
    mp = assets / "manifest.json"
    if mp.exists():
        previous = json.loads(mp.read_text(encoding="utf-8"))
        if previous.get("fingerprint") != info["fingerprint"]:
            raise ValueError("La carpeta contiene otro diseño. Elegí otra carpeta de salida.")
    elif any(assets.rglob("*.png")) and not overwrite:
        raise ValueError("La carpeta tiene PNG sin manifiesto. Elegí otra carpeta o usá --overwrite.")
    mp.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    # The Kindle player needs only a shell and eips, with no JSON parser.
    (assets / "player.conf").write_text(
        project["languages"]["mode"] + "\n" + " ".join(project["languages"]["locales"]) + "\n",
        encoding="utf-8")
    import shutil
    shutil.copyfile(ROOT / "kindle/play.sh", assets / "play.sh")
    copy_koreader_plugin(out / "literatureclock.koplugin")
    shutil.copyfile(ROOT / "kindle/instructions.txt", out / "instructions.txt")
    locales = project["languages"]["locales"]
    locale_jobs = []
    total = 0
    for loc in locales:
        folder = assets / loc
        folder.mkdir(exist_ok=True)
        counts = variant_counts(loc, project["include_unsafe"])
        if image_set == "one":
            counts = [1] * len(counts)
        pending = []
        for t, count in zip(times(), counts):
            for variant in range(count):
                path = folder / image_name(t, variant)
                if overwrite or not path.exists():
                    pending.append(make_job(loc, t, path, project, legacy_style, variant))
        locale_jobs.append((loc, folder, counts, pending))
        total += len(counts) if overwrite else sum(counts)

    started = time.monotonic()
    completed = total - sum(len(pending) for _, _, _, pending in locale_jobs)
    percent = int(completed * 100 / total) if total else 100
    rendered = 0
    for locale_index, (loc, folder, counts, pending) in enumerate(locale_jobs, start=1):
        locale_total = sum(counts)
        locale_completed = locale_total - len(pending)
        if locale_index > 1 and pending:
            print(flush=True)
        for i in range(0, len(pending), 50):
            render(pending[i:i+50])
            batch_size = min(50, len(pending) - i)
            completed += batch_size
            locale_completed += batch_size
            rendered += batch_size
            percent = completed * 100 / total if total else 100
            elapsed = time.monotonic() - started
            rate = rendered / elapsed if elapsed else 0
            remaining = (total - completed) / rate if rate > 0 else 0
            minutes, seconds = divmod(int(remaining + 0.5), 60)
            eta = f"{minutes}m {seconds:02d}s" if minutes else f"{seconds}s"
            print(f"[{locale_index}/{len(locales)}] {loc} {locale_completed} / {locale_total} "
                  f"({percent:.1f}% - ETA {eta})", flush=True)
        (folder / "counts.txt").write_text("".join(f"{n}\n" for n in counts), encoding="utf-8")
    return out

def estimate_bundle(project, legacy_style=None, image_set="one"):
    """Estimate PNG payload using checked-in render measurements and real quote counts."""
    import csv
    table = ROOT / "image-size-benchmarks.csv"
    rows = list(csv.DictReader(table.open(encoding="utf-8")))
    design = project["design"]
    key = (design.get("font", "serif"), design.get("background_style", "plain"), design.get("border", "none"),
           design.get("display", "mono"), str(design.get("mono_quality", 8)))
    row = next((r for r in rows if (r["font"], r["background"], r["border"], r["display"], r["quality"]) == key), None)
    if row is None and key[3] == "mono":
        quality = int(key[4])
        low = next((r for r in rows if (r["font"], r["background"], r["border"], r["display"], r["quality"]) == (*key[:4], str(quality - 1))), None)
        high = next((r for r in rows if (r["font"], r["background"], r["border"], r["display"], r["quality"]) == (*key[:4], str(quality + 1))), None)
        if low and high:
            interpolated = round((int(low["bytes"]) + int(high["bytes"])) / 2)
            row = {"bytes": str(interpolated)}
    if row is None:
        row = next(r for r in rows if (r["font"], r["background"], r["border"], r["display"], r["quality"]) == ("serif", "plain", "none", "mono", "8"))
    per_image = int(row["bytes"])
    count = sum(sum(1 if image_set == "one" else n for n in variant_counts(loc, project["include_unsafe"])) for loc in project["languages"]["locales"])
    total = count * per_image
    print()
    print(terminal_style("╭─ Literary Clock · Generation ─╮", "1;36"), flush=True)
    print(terminal_style("│ Image size estimate", "1") +
          f": {total / 1024 / 1024:.1f} MiB ({count:,} PNG; about {per_image / 1024:.1f} KiB each).", flush=True)
    print("│ Estimate covers images; the final package also includes supporting files.", flush=True)
    if len(project["languages"]["locales"]) >= 4:
        print(terminal_style(f"│ Warning: {count:,} images may take several minutes to generate; live ETA updates will appear during rendering.", "33"), flush=True)
    print(terminal_style("╰───────────────────────────────╯", "36"), flush=True)
    return total

def variant_counts(locale, include_unsafe=False):
    variants = quote_variants(locale, include_unsafe)
    return [max(1, len(variants.get(t, []))) for t in times()]

def override_languages(project, locales, mode=None):
    if locales == ["all"]:
        locales = LOCALES[:]
    if locales is not None:
        project["languages"] = {"locales": locales, "mode": mode or ("single" if len(locales) == 1 else "rotate")}
    elif mode:
        project["languages"]["mode"] = mode
    return config.normalize(project, LOCALES)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "project.json", help="Archivo JSON del proyecto")
    parser.add_argument("--include-unsafe", action="store_true", default=None)
    parser.add_argument("--footer-style", choices=FOOTER_STYLES, help="Diseño anterior, para compatibilidad")
    parser.add_argument("--device", choices=DEVICES, help="Perfil de dimensiones de pantalla")
    parser.add_argument("--layout", choices=config.LAYOUTS)
    parser.add_argument("--width", type=int)
    parser.add_argument("--height", type=int)
    parser.add_argument("--font", choices=config.FONTS)
    font_source = parser.add_mutually_exclusive_group()
    font_source.add_argument("--google-font", help="Nombre de familia de Google Fonts")
    font_source.add_argument("--local-font", type=Path, help="Archivo TTF u OTF")
    parser.add_argument("--background-style", choices=assets.BACKGROUNDS)
    parser.add_argument("--background-photo", type=Path, help="Foto PNG, JPEG o WebP")
    parser.add_argument("--border", choices=assets.BORDERS)
    parser.add_argument("--body-align", choices=("auto", *config.ALIGNS))
    parser.add_argument("--font-weight", choices=("regular", "bold"))
    parser.add_argument("--theme", choices=config.THEMES)
    parser.add_argument("--display", choices=config.DISPLAYS)
    parser.add_argument("--mono-quality", type=int, choices=range(1, 9), metavar="1-8",
                        help="Niveles de gris monocromos (1 ahorra más; 8 conserva todos; por defecto 8)")
    parser.add_argument("--text-color")
    parser.add_argument("--highlight-color")
    parser.add_argument("--background-color")
    parser.add_argument("--header", choices=config.HEADERS)
    parser.add_argument("--header-align", choices=config.ALIGNS)
    parser.add_argument("--time-format", choices=("12", "24"), help="Formato de hora en la cabecera")
    parser.add_argument("--header-text")
    parser.add_argument("--attribution", choices=config.ATTRIBUTIONS)
    parser.add_argument("--attribution-align", choices=config.ALIGNS)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("devices", help="Lista perfiles de pantalla disponibles")
    sub.add_parser("languages", help="Lista idiomas disponibles")
    sub.add_parser("validate", help="Valida y muestra la configuración")
    for name in ("sample", "generate", "export", "frame"):
        p = sub.add_parser(name)
        p.add_argument("--locales", nargs="+", help="Códigos de idioma o all")
        p.add_argument("--mode", choices=["single", "fixed", "rotate"])
        if name == "generate":
            p.add_argument("--image-set", choices=("all", "one"), default="one", help="Por defecto una imagen por minuto; all conserva todas las citas disponibles")
            p.add_argument("--format", choices=("images", "text"), default="images", help="Formato del reloj")
            p.add_argument("--quote-set", choices=("all", "one"), default="one", help="Citas por minuto en formato texto")
        # Accept design switches on either side of the subcommand. Suppressed
        # subparser defaults preserve values supplied before the subcommand.
        p.add_argument("--device", choices=DEVICES, default=argparse.SUPPRESS)
        p.add_argument("--layout", choices=config.LAYOUTS, default=argparse.SUPPRESS)
        p.add_argument("--width", type=int, default=argparse.SUPPRESS)
        p.add_argument("--height", type=int, default=argparse.SUPPRESS)
        p.add_argument("--font", choices=config.FONTS, default=argparse.SUPPRESS)
        font_source = p.add_mutually_exclusive_group()
        font_source.add_argument("--google-font", default=argparse.SUPPRESS)
        font_source.add_argument("--local-font", type=Path, default=argparse.SUPPRESS)
        p.add_argument("--background-style", choices=assets.BACKGROUNDS, default=argparse.SUPPRESS)
        p.add_argument("--background-photo", type=Path, default=argparse.SUPPRESS)
        p.add_argument("--border", choices=assets.BORDERS, default=argparse.SUPPRESS)
        p.add_argument("--body-align", choices=("auto", *config.ALIGNS), default=argparse.SUPPRESS)
        p.add_argument("--font-weight", choices=("regular", "bold"), default=argparse.SUPPRESS)
        p.add_argument("--theme", choices=config.THEMES, default=argparse.SUPPRESS)
        p.add_argument("--display", choices=config.DISPLAYS, default=argparse.SUPPRESS)
        p.add_argument("--text-color", default=argparse.SUPPRESS)
        p.add_argument("--highlight-color", default=argparse.SUPPRESS)
        p.add_argument("--background-color", default=argparse.SUPPRESS)
        p.add_argument("--header", choices=config.HEADERS, default=argparse.SUPPRESS)
        p.add_argument("--header-align", choices=config.ALIGNS, default=argparse.SUPPRESS)
        p.add_argument("--header-text", default=argparse.SUPPRESS)
        p.add_argument("--time-format", choices=("12", "24"), default=argparse.SUPPRESS)
        p.add_argument("--attribution", choices=config.ATTRIBUTIONS, default=argparse.SUPPRESS)
        p.add_argument("--attribution-align", choices=config.ALIGNS, default=argparse.SUPPRESS)
        p.add_argument("--mono-quality", type=int, choices=range(1, 9), metavar="1-8",
                       default=argparse.SUPPRESS,
                       help="Niveles de gris monocromos (por defecto 8)")
        if name == "sample":
            p.add_argument("--out", type=Path, help="Carpeta dentro de images/ (por defecto samples)")
            p.add_argument("--time", default="12:00")
        elif name == "generate":
            p.add_argument("--out", type=Path, help="Carpeta dentro de images/")
            p.add_argument("--overwrite", action="store_true")
            p.add_argument("--clock-name", help="Nombre para instalar este reloj junto a otros en LiteratureClock/clocks/")
            p.add_argument("--no-review", action="store_true", help="Genera la colección sin revisar una imagen de muestra")
        elif name == "export":
            p.add_argument("--out", type=Path, default=ROOT / "catalogue.json")
        else:
            p.add_argument("--time", required=True)
            p.add_argument("--dir", type=Path)
    p = sub.add_parser("preview")
    p.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    try:
        raw_config = json.loads(args.config.read_text(encoding="utf-8"))
        lang_config = raw_config.get("languages", {}) if isinstance(raw_config, dict) else {}
        auto_locale = isinstance(lang_config, dict) and lang_config.get("locales", ["auto"]) == ["auto"]
        project = config.load(args.config, LOCALES)
        if auto_locale and getattr(args, "locales", None) is None and args.command in ("sample", "generate", "export", "frame"):
            selected, system_tag, matched = config.detect_locale(LOCALES)
            if matched:
                print(f"Using system locale: {selected}")
            else:
                print(f"System locale {system_tag} is not supported; using {selected}.")
        design = project["design"]
        if args.device:
            device = DEVICES[args.device]
            layout = args.layout or design["layout"]
            w, h = sorted((device["width"], device["height"]))
            design["layout"] = layout
            design["width"], design["height"] = (w, h) if layout == "vertical" else (h, w)
        elif args.layout and args.layout != design["layout"]:
            design["layout"] = args.layout
            design["width"], design["height"] = config.LAYOUTS[args.layout]
        for key in ("width", "height", "font", "body_align", "font_weight", "theme", "display"):
            value = getattr(args, key)
            if value is not None:
                design[key] = value
                if key == "font":
                    design["custom_font"] = None
        if args.mono_quality is not None:
            design["mono_quality"] = args.mono_quality
        if args.google_font:
            design["custom_font"] = {"source": "google", "value": args.google_font}
        if args.local_font:
            design["custom_font"] = {"source": "local", "value": assets.save_asset(args.local_font.read_bytes(), "font")}
        if args.background_style:
            design["background_style"] = args.background_style
            design["background_photo"] = None
        if args.background_photo:
            design["background_photo"] = assets.save_asset(args.background_photo.read_bytes(), "photo")
        if args.border:
            design["border"] = args.border
        for key in ("text", "highlight", "background"):
            value = getattr(args, key + "_color")
            if value is not None:
                design["colors"][key] = value
        for key, value in (("content", args.header), ("align", args.header_align), ("text", args.header_text), ("time_format", args.time_format)):
            if value is not None:
                design["header"][key] = value
        if args.attribution is not None:
            design["attribution"]["style"] = args.attribution
        if args.attribution_align is not None:
            design["attribution"]["align"] = args.attribution_align
        project = config.normalize(project, LOCALES)
        if args.include_unsafe is not None:
            project["include_unsafe"] = args.include_unsafe
        mode = getattr(args, "mode", None)
        if mode == "fixed":
            mode = "single"
        project = override_languages(project, getattr(args, "locales", None), mode)
        legacy = args.footer_style
        if args.command == "preview" and legacy:
            parser.error("La vista previa usa design de project.json; --footer-style es solo para generación heredada.")
        if args.command == "languages":
            print("\n".join(LOCALES))
        elif args.command == "devices":
            for key, device in DEVICES.items():
                print(f"{key}: {device['name']} ({device['width']} × {device['height']})")
        elif args.command == "validate":
            print(json.dumps(project, ensure_ascii=False, indent=2))
        elif args.command == "sample":
            warn_font_coverage(project, legacy)
            folder = image_output(args.out or "samples")
            folder.mkdir(parents=True, exist_ok=True)
            render([make_job(loc, args.time, folder / f"{loc}.png", project, legacy)
                    for loc in project["languages"]["locales"]])
            print(folder)
        elif args.command == "generate":
            if args.format == "text":
                from text_clock import generate_text
                destination = generation_output(args.out, project, legacy)
                if args.out is None:
                    destination = destination.with_name(destination.name + "-text")
                print(generate_text(project, destination,
                                    args.overwrite, args.clock_name, args.quote_set).resolve())
                return
            estimate_bundle(project, legacy, args.image_set)
            from preview import review_image
            if not args.no_review and not review_image(project, legacy):
                return
            print(generate(project, generation_output(args.out, project, legacy), args.overwrite, legacy, args.clock_name, args.image_set).resolve())
        elif args.command == "frame":
            loc = choose_locale(args.time, project["languages"]["locales"], project["languages"]["mode"])
            folder = image_output(args.dir) if args.dir is not None else default_output(project, legacy)
            print((folder / loc / (args.time.replace(":", "") + ".png")).resolve())
        elif args.command == "export":
            data = {loc: {t: quote_at(loc, t, project["include_unsafe"]) for t in times()}
                    for loc in project["languages"]["locales"]}
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(args.out.resolve())
        elif args.command == "preview":
            from preview import serve
            serve(args.port, project, legacy)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
