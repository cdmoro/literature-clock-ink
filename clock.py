#!/usr/bin/env python3
"""Generate literary clock images, catalogues and a local preview."""
import argparse
import csv
from functools import lru_cache
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess

from PIL import Image
import project_config as config

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
IMAGE_ROOT = ROOT / "images"
DEVICES = json.loads((ROOT / "device-profiles.json").read_text(encoding="utf-8"))
LOCALE_NAMES = json.loads((ROOT / "locale-names.json").read_text(encoding="utf-8"))
LOCALES = sorted(p.name[7:-4] for p in (ROOT / "quotes").glob("quotes.*.csv"))
FOOTER_STYLES = ("inline", "stacked", "centered", "split", "reference", "reference-landscape")
INCLUDE_UNSAFE = False

def compile_renderer():
    CACHE.mkdir(exist_ok=True)
    source = ROOT / "src/render.swift"
    binary = CACHE / "render"
    if not binary.exists() or binary.stat().st_mtime < source.stat().st_mtime:
        subprocess.run(["swiftc", "-module-cache-path", str(CACHE / "modules"),
                        str(source), "-o", str(binary)], check=True)
    return binary

def clean_text(value):
    value = html.unescape(value or "")
    value = re.sub(r"</?(?:br|p|i|b|em|strong)\b[^>]*>", " ", value, flags=re.I)
    return " ".join(value.split())

@lru_cache(maxsize=None)
def catalogue(locale, include_unsafe=False):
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
            item = dict(locale=locale, time=time, quote=quote, highlight=highlight,
                        title=clean_text(row.get("Title")), author=clean_text(row.get("Author")), fallback=False)
            if time not in result or rank < result[time][0]:
                result[time] = (rank, item)
    return {t: item for t, (_, item) in result.items()}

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

def quote_at(locale, time, include_unsafe=False):
    if time not in times():
        raise ValueError("Hora inválida")
    return catalogue(locale, include_unsafe).get(time) or dict(
        locale=locale, time=time, quote=time, highlight=time, title="", author="", fallback=True)

def make_job(locale, time, path, project, legacy_style=None):
    item = quote_at(locale, time, project["include_unsafe"])
    return dict(item, localeName=LOCALE_NAMES.get(locale, locale), path=str(path.resolve()), footerStyle=legacy_style or "project",
                **({} if legacy_style else {"design": project["design"]}))

def render(jobs):
    if not jobs:
        return
    subprocess.run([str(compile_renderer())], input=json.dumps(jobs, ensure_ascii=False).encode(), check=True)
    for job in jobs:
        path = Path(job["path"])
        with Image.open(path) as image:
            output = image.convert("RGB" if job.get("design", {}).get("display") == "color" else "L")
            output.save(path, optimize=True)

@lru_cache(maxsize=1)
def source_fingerprint():
    digest = hashlib.sha256()
    sources = [ROOT / "clock.py", ROOT / "project_config.py", ROOT / "src/render.swift", ROOT / "locale-names.json", ROOT / "device-profiles.json", ROOT / "kindle/play.sh"]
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

def manifest(project, legacy_style=None):
    design = project["design"]
    if legacy_style:
        dims = (1024, 758) if legacy_style == "reference-landscape" else (758, 1024)
    else:
        dims = (design["width"], design["height"])
    return {"version": 1, "fingerprint": identity(project, legacy_style),
            "width": dims[0], "height": dims[1], "languages": project["languages"],
            "display": design["display"] if not legacy_style else "mono",
            "pattern": "{locale}/{HHMM}.png", "project": project, "legacy_style": legacy_style}

def generate(project, out, overwrite=False, legacy_style=None):
    out = image_output(out)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists() or (out / "player.conf").exists():
        raise ValueError("La carpeta usa la estructura anterior. Elegí otra carpeta con --out para conservarla.")
    assets = out / "LiteraryClock"
    assets.mkdir(exist_ok=True)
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
    shutil.copytree(ROOT / "kindle/koreader/literaryclock.koplugin",
                    out / "literaryclock.koplugin", dirs_exist_ok=True)
    shutil.copyfile(ROOT / "kindle/instructions.txt", out / "instructions.txt")
    for loc in project["languages"]["locales"]:
        folder = assets / loc
        folder.mkdir(exist_ok=True)
        pending = [make_job(loc, t, folder / (t.replace(":", "") + ".png"), project, legacy_style)
                   for t in times() if overwrite or not (folder / (t.replace(":", "") + ".png")).exists()]
        for i in range(0, len(pending), 50):
            render(pending[i:i+50])
            print(loc, min(i+50, len(pending)), "/", len(pending), flush=True)
    return out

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
    parser.add_argument("--body-align", choices=("auto", *config.ALIGNS))
    parser.add_argument("--font-weight", choices=("regular", "bold"))
    parser.add_argument("--theme", choices=config.THEMES)
    parser.add_argument("--display", choices=config.DISPLAYS)
    parser.add_argument("--text-color")
    parser.add_argument("--highlight-color")
    parser.add_argument("--background-color")
    parser.add_argument("--header", choices=config.HEADERS)
    parser.add_argument("--header-align", choices=config.ALIGNS)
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
        if name == "sample":
            p.add_argument("--out", type=Path, help="Carpeta dentro de images/ (por defecto samples)")
            p.add_argument("--time", default="12:00")
        elif name == "generate":
            p.add_argument("--out", type=Path, help="Carpeta dentro de images/")
            p.add_argument("--overwrite", action="store_true")
        elif name == "export":
            p.add_argument("--out", type=Path, default=ROOT / "catalogue.json")
        else:
            p.add_argument("--time", required=True)
            p.add_argument("--dir", type=Path)
    p = sub.add_parser("preview")
    p.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    try:
        project = config.load(args.config, LOCALES)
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
        for key in ("text", "highlight", "background"):
            value = getattr(args, key + "_color")
            if value is not None:
                design["colors"][key] = value
        for key, value in (("content", args.header), ("align", args.header_align), ("text", args.header_text)):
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
            folder = image_output(args.out or "samples")
            folder.mkdir(parents=True, exist_ok=True)
            render([make_job(loc, args.time, folder / f"{loc}.png", project, legacy)
                    for loc in project["languages"]["locales"]])
            print(folder)
        elif args.command == "generate":
            print(generate(project, image_output(args.out) if args.out is not None else default_output(project, legacy), args.overwrite, legacy).resolve())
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
