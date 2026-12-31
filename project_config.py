"""Validation and normalization of portable clock project configurations."""
import hashlib
import json
import locale
import os
import re
import design_assets as assets
from pathlib import Path

LAYOUTS = {"vertical": (758, 1024), "horizontal": (1024, 758)}
HEADERS = ("none", "time", "locale", "language", "time_locale", "time_language", "text")
ALIGNS = ("left", "center", "right")
ATTRIBUTIONS = ("none", "author_title", "title_author", "inline", "author", "title")
FONTS = ("serif", "sans", "monospace")
THEMES = ("light", "dark")
DISPLAYS = ("mono", "color")

def choice(value, allowed, name):
    if not isinstance(value, str) or value not in allowed:
        raise ValueError(f"{name}: elegí entre {', '.join(allowed)}")
    return value

def number(value, low, high, name, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
        raise ValueError(f"{name}: debe estar entre {low} y {high}")
    if integer and int(value) != value:
        raise ValueError(f"{name}: debe ser entero")
    return int(value) if integer else float(value)

def object_value(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"{name}: se esperaba un objeto")
    return value

def known_keys(value, allowed, name):
    extra = set(value) - set(allowed)
    if extra:
        raise ValueError(f"{name}: campos desconocidos: {', '.join(sorted(extra))}")

def detect_locale(available):
    """Return the best supported locale for the current OS, plus detection details."""
    candidates = []
    for key in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        candidates.extend(os.environ.get(key, "").split(":"))
    try:
        detected = locale.getlocale(locale.LC_MESSAGES)[0]
        if detected:
            candidates.append(detected)
    except (AttributeError, locale.Error, ValueError):
        pass

    for candidate in candidates:
        tag = candidate.split(".", 1)[0].split("@", 1)[0].replace("_", "-").strip()
        if not tag or tag.lower() in {"c", "posix"}:
            continue
        exact = next((item for item in available if item.lower() == tag.lower()), None)
        if exact:
            return exact, tag, True
        language = tag.split("-", 1)[0].lower()
        same_language = next((item for item in available if item.split("-", 1)[0].lower() == language), None)
        if same_language:
            return same_language, tag, True

    english = next((item for item in available if item.lower() == "en-gb"), None)
    if english is None:
        english = next((item for item in available if item.split("-", 1)[0].lower() == "en"), None)
    if english is None:
        english = available[0]
    system_tag = next((c.split(".", 1)[0].split("@", 1)[0].replace("_", "-") for c in candidates if c.strip()), "unknown")
    return english, system_tag, False

def normalize_design(raw):
    d = object_value(raw, "design")
    known_keys(d, ("layout", "width", "height", "header", "attribution", "ink", "highlight", "max_font_size", "font", "body_align", "font_weight", "theme", "display", "mono_quality", "colors", "custom_font", "background_style", "background_photo", "border"), "design")
    layout = choice(d.get("layout", "vertical"), LAYOUTS, "layout")
    w, h = LAYOUTS[layout]
    w = number(d.get("width", w), 200, 4096, "width", True)
    h = number(d.get("height", h), 200, 4096, "height", True)
    if (layout == "vertical" and w >= h) or (layout == "horizontal" and w <= h):
        raise ValueError("Las dimensiones no coinciden con el layout")
    header = object_value(d.get("header", {}), "header")
    attribution = object_value(d.get("attribution", {}), "attribution")
    known_keys(header, ("content", "align", "text", "time_format"), "header")
    known_keys(attribution, ("style", "align"), "attribution")
    label = header.get("text", "")
    if not isinstance(label, str) or len(label) > 120:
        raise ValueError("header.text debe ser texto de hasta 120 caracteres")
    if label.count("||") > 1:
        raise ValueError("header.text admite un solo separador ||")
    colors = object_value(d.get("colors", {}), "colors")
    known_keys(colors, ("text", "highlight", "background"), "colors")
    palette = {}
    for key in ("text", "highlight", "background"):
        value = colors.get(key)
        if value is not None and (not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value)):
            raise ValueError(f"colors.{key}: usá #RRGGBB o null")
        palette[key] = value.lower() if value else None
    custom = d.get("custom_font")
    if custom is not None:
        custom = object_value(custom, "custom_font")
        known_keys(custom, ("source", "value"), "custom_font")
        source = choice(custom.get("source"), ("google", "local"), "custom_font.source")
        value = custom.get("value")
        pattern = r"[A-Za-z0-9][A-Za-z0-9 -]{0,79}" if source == "google" else r"[a-f0-9]{64}"
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            raise ValueError("custom_font.value inválido")
        custom = {"source": source, "value": value}
    photo = d.get("background_photo")
    if photo is not None and (not isinstance(photo, str) or not re.fullmatch(r"[a-f0-9]{64}", photo)):
        raise ValueError("background_photo inválido")
    ink = number(d.get("ink", .36), 0, .85, "ink")
    highlight = number(d.get("highlight", 0), 0, .85, "highlight")
    if highlight > ink:
        raise ValueError("highlight debe ser igual o más oscuro que ink")
    return {
        "layout": layout, "width": w, "height": h,
        "font": choice(d.get("font", "serif"), FONTS, "font"),
        "custom_font": custom,
        "background_style": choice(d.get("background_style", "plain"), assets.BACKGROUNDS, "background_style"),
        "background_photo": photo,
        "border": choice(d.get("border", "none"), assets.BORDERS, "border"),
        "body_align": choice(d.get("body_align", "auto"), ("auto", *ALIGNS), "body_align"),
        "font_weight": choice(d.get("font_weight", "regular"), ("regular", "bold"), "font_weight"),
        "theme": choice(d.get("theme", "light"), THEMES, "theme"),
        "display": choice(d.get("display", "mono"), DISPLAYS, "display"),
        "mono_quality": number(d.get("mono_quality", 8), 1, 8, "mono_quality", True),
        "colors": palette,
        "header": {"content": choice(header.get("content", "time"), HEADERS, "header.content"),
                   "align": choice(header.get("align", "center"), ALIGNS, "header.align"), "text": label,
                   "time_format": choice(header.get("time_format", "24"), ("12", "24"), "header.time_format")},
        "attribution": {"style": choice(attribution.get("style", "title_author"), ATTRIBUTIONS, "attribution.style"),
                        "align": choice(attribution.get("align", "right"), ALIGNS, "attribution.align")},
        "ink": ink, "highlight": highlight,
        "max_font_size": number(d.get("max_font_size", 160), 16, 300, "max_font_size", True)
    }

def normalize(raw, available):
    p = object_value(raw, "proyecto")
    known_keys(p, ("version", "name", "design", "languages", "include_unsafe"), "proyecto")
    if type(p.get("version", 1)) is not int or p.get("version", 1) != 1:
        raise ValueError("Versión de configuración desconocida")
    name = p.get("name", "clock")
    if not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,60}", name):
        raise ValueError("name admite letras ASCII, números, guiones y guiones bajos")
    lang = object_value(p.get("languages", {}), "languages")
    known_keys(lang, ("mode", "locales"), "languages")
    mode = choice(lang.get("mode", "single"), ("single", "rotate"), "languages.mode")
    locales = lang.get("locales", ["auto"])
    if locales == ["auto"]:
        locales = [detect_locale(available)[0]]
    if not isinstance(locales, list) or not locales or any(not isinstance(x, str) or x not in available for x in locales):
        raise ValueError("languages.locales debe contener idiomas disponibles")
    if len(set(locales)) != len(locales):
        raise ValueError("No repitas idiomas")
    if mode == "single" and len(locales) != 1:
        raise ValueError("El modo single requiere exactamente un idioma")
    unsafe = p.get("include_unsafe", False)
    if not isinstance(unsafe, bool):
        raise ValueError("include_unsafe debe ser booleano")
    return {"version": 1, "name": name, "design": normalize_design(p.get("design", {})),
            "languages": {"mode": mode, "locales": locales}, "include_unsafe": unsafe}

def load(path, available):
    return normalize(json.loads(Path(path).read_text(encoding="utf-8")), available)

def fingerprint(project):
    content = {k: project[k] for k in ("version", "design", "include_unsafe")}
    return hashlib.sha256(json.dumps(content, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
