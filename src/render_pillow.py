"""Portable clock image renderer. Requires Pillow and installed fonts."""
from functools import lru_cache
import os
from pathlib import Path
import re
import unicodedata

from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps, features
import design_assets as assets

PAPER_TEXTURE_STRENGTH = .10


@lru_cache(maxsize=256)
def custom_font_at(path, size):
    """Reuse FreeType faces across the thousands of frames in a collection."""
    return ImageFont.truetype(path, size)


def keep_highlight_together(value):
    """Keep short expressions together while allowing long highlights to wrap."""
    return bool(value.strip()) and len(value.strip()) <= 20 and len(value.split()) <= 3


@lru_cache(maxsize=1)
def font_files():
    roots = [
        Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
        Path("/System/Library/Fonts"), Path("/Library/Fonts"),
        Path.home() / "Library/Fonts", Path.home() / ".local/share/fonts",
        Path("/usr/share/fonts"), Path("/usr/local/share/fonts"),
    ]
    files = {}
    for root in roots:
        if root.is_dir():
            for path in sorted(root.rglob("*")):
                if path.suffix.lower() in (".ttf", ".ttc", ".otf"):
                    key = unicodedata.normalize("NFKC", path.name).casefold().replace(" ", "")
                    files.setdefault(key, path)
    return files


@lru_cache(maxsize=1024)
def font_for(locale, family, size, bold=False):
    files = font_files()
    script_fonts = {
        "ar": ["arial.ttf", "geeza-pro.ttc", "dejavusans.ttf"],
        "he": ["arial.ttf", "arialhebrew.ttc", "dejavusans.ttf"],
        "ja": ["meiryo.ttc", "msgothic.ttc", "ヒラギノ明朝pron.ttc", "ヒラギノ角ゴシックw4.ttc", "notosanscjk-regular.ttc"],
        "zh": ["msyh.ttc", "simsun.ttc", "hiraginosansgb.ttc", "songti.ttc", "notosanscjk-regular.ttc"],
        "ko": ["malgun.ttf", "applegothic.ttf", "notosanscjk-regular.ttc"],
    }
    language = locale.split("-")[0]
    if language in script_fonts:
        names = script_fonts[language]
    elif family == "monospace":
        names = ["consolab.ttf" if bold else "consola.ttf", "menlo.ttc", "dejavusansmono.ttf"]
    elif family == "sans":
        names = ["arialbd.ttf" if bold else "arial.ttf", "helvetica.ttc", "dejavusans.ttf"]
    else:
        names = ["georgiabold.ttf" if bold else "georgia.ttf",
                 "georgiab.ttf" if bold else "georgia.ttf",
                 "timesbd.ttf" if bold else "times.ttf",
                 "dejavuserif-bold.ttf" if bold else "dejavuserif.ttf"]
    for name in names:
        if name in files:
            return ImageFont.truetype(str(files[name]), size)
    if language in ("ja", "zh", "ko"):
        raise ValueError(f"Install a font for {language} to render this language.")
    return ImageFont.load_default()


def color(value, default):
    return ImageColor.getrgb(value) if value else default


def render_background(design, width, height):
    """Render the static paper and frame shared by image and text clocks."""
    dark = design.get("theme") == "dark"
    palette = design.get("colors", {})
    foreground = color(palette.get("text"), (255, 255, 255) if dark else (0, 0, 0))
    background = color(palette.get("background"), (0, 0, 0) if dark else (255, 255, 255))
    image = Image.new("RGB", (width, height), background)
    style = design.get("background_style", "plain")
    photo = design.get("background_photo")
    if photo:
        with Image.open(assets.asset_path(photo, "photo")) as source:
            texture = ImageOps.fit(ImageOps.exif_transpose(source).convert("L"), image.size)
        texture = ImageOps.colorize(texture, background, foreground)
        image = Image.blend(image, texture, .055)
    elif style != "plain":
        strength = PAPER_TEXTURE_STRENGTH if style == "paper" else .10 if style == "botanical" else .075
        mask = assets.texture_mask(style, width, height).point(lambda v: round(v * strength))
        image = Image.composite(Image.new("RGB", image.size, foreground), image, mask)
    border = design.get("border", "none")
    if border in ("ornament", "deco"):
        mask = assets.texture_mask(border, width, height, True).point(lambda v: round(v * .50))
        image = Image.composite(Image.new("RGB", image.size, foreground), image, mask)
    draw = ImageDraw.Draw(image)
    if border in ("thin", "rounded", "double"):
        edge = tuple(round(a * .65 + b * .35) for a, b in zip(background, foreground))
        inset = max(6, round(min(width, height) * .018))
        box = (inset, inset, width-inset-1, height-inset-1)
        if border == "rounded":
            draw.rounded_rectangle(box, radius=round(min(width, height) * .02), outline=edge, width=1)
        else:
            draw.rectangle(box, outline=edge, width=1)
        if border == "double":
            inset += max(3, round(min(width, height) * .005))
            draw.rectangle((inset, inset, width-inset-1, height-inset-1), outline=edge, width=1)
    return image


def render_job(job):
    design = job.get("design") or {}
    locale = job["locale"]
    rtl = locale.startswith(("ar", "he"))
    raqm = features.check_feature("raqm")
    direction = {"direction": "rtl"} if rtl and raqm else {}
    visual = lambda value: value
    if rtl and not raqm:
        try:
            from bidi.algorithm import get_display
            import arabic_reshaper
        except ImportError as exc:
            raise ValueError("Install the dependencies with: python -m pip install -r requirements.txt") from exc
        def visual(value):
            if locale.startswith("ar"):
                value = arabic_reshaper.reshape(value)
            return get_display(value, base_dir="R")
    family = design.get("font", "serif")
    landscape = design.get("layout") == "horizontal" or job.get("footerStyle") == "reference-landscape"
    width = design.get("width", 1024 if landscape else 758)
    height = design.get("height", 758 if landscape else 1024)
    dark = design.get("theme") == "dark"
    palette = design.get("colors", {})
    foreground = color(palette.get("text"), (255, 255, 255) if dark else (0, 0, 0))
    background = color(palette.get("background"), (0, 0, 0) if dark else (255, 255, 255))
    ink_level = design.get("ink", .36)
    highlight_level = design.get("highlight", 0)
    gray = lambda n: (round(255 * n),) * 3
    ink = color(palette.get("text"), gray(1 - ink_level if dark else ink_level))
    highlight = color(palette.get("highlight"), gray(1 - highlight_level if dark else highlight_level))
    image = render_background(design, width, height)
    draw = ImageDraw.Draw(image)
    border = design.get("border", "none")
    left = round(width * .055) if design else (78 if landscape else 42)
    span = width - 2 * left
    header = design.get("header", {})
    attribution = design.get("attribution", {})
    reference = job.get("footerStyle") in ("reference", "reference-landscape")
    top = round(height * (.09 if header.get("content") == "none" else .15)) if design else (
        (205 if landscape else 155) if reference else 40)
    limit = round(height * (.95 if attribution.get("style") == "none" else .80) - top) if design else (
        (345 if landscape else 590) if reference else 820)

    custom_path = assets.resolve_font(design.get("custom_font"))

    def font(size, bold=False):
        if custom_path:
            return custom_font_at(str(custom_path), max(1, int(size)))
        return font_for(locale, family, max(1, int(size)), bold)

    def measure(text, face):
        return draw.textlength(visual(text), font=face, **direction)

    def lines(text, face, available):
        # CJK passages can wrap between characters as well as at spaces.
        highlight = job.get("highlight", "")
        needle = highlight if text == job["quote"] and keep_highlight_together(highlight) else ""
        if needle:
            text = re.sub(re.escape(needle), lambda m: m.group().replace(" ", "\u00a0"), text, count=1, flags=re.IGNORECASE)
        if locale.startswith(("ja", "zh")):
            protected = needle.replace(" ", "\u00a0") if needle else ""
            parts = re.split(f"({re.escape(protected)})", text, flags=re.IGNORECASE) if protected else [text]
            tokens = [token for index, part in enumerate(parts) for token in ([part] if index % 2 else list(part))]
        else:
            tokens = re.findall(r"(?:[^\s]|\u00a0)+(?:[^\S\u00a0])*|[^\S\u00a0]+", text)
        result, line = [], ""
        for token in tokens:
            if line and measure((line + token).rstrip(), face) > available:
                result.append(line.rstrip())
                line = ""
            if measure(token.rstrip(), face) > available:
                for char in token:
                    if line and measure(line + char, face) > available:
                        result.append(line)
                        line = ""
                    line += char
            else:
                line += token if line else token.lstrip()
        if line:
            result.append(line.rstrip())
        return [row.replace("\u00a0", " ") for row in result] or [""]

    def line_height(face, size, spacing=0):
        ascent, descent = face.getmetrics() if hasattr(face, "getmetrics") else (size, 3)
        return max(1, round(ascent + descent + size * spacing))

    def text_block(text, x, y, available, size, fill, align="center", bold=False, max_height=None):
        face = font(size, bold)
        rows = lines(text, face, available)
        step = line_height(face, size)
        while max_height and len(rows) * step > max_height and size > 10:
            size -= 1
            face = font(size, bold)
            rows = lines(text, face, available)
            step = line_height(face, size)
        for row in rows:
            w = measure(row, face)
            dx = 0 if align == "left" else available - w if align == "right" else (available - w) / 2
            draw.text((x + dx, y), visual(row), font=face, fill=fill, anchor="lt", **direction)
            y += step

    content = header.get("content")
    if design and content != "none":
        header_y = height * (.055 if border != "none" else .035)
        hour, minute = map(int, job["time"].split(":"))
        shown_time = f"{hour % 12 or 12}:{minute:02d} {'AM' if hour < 12 else 'PM'}" if header.get("time_format", "24") == "12" else job["time"]
        label = {"time": shown_time, "locale": locale, "language": job.get("localeName", locale),
                 "time_locale": shown_time + " · " + locale,
                 "time_language": shown_time + " · " + job.get("localeName", locale)}.get(content, header.get("text", ""))
        for key, value in {"time": shown_time, "locale": locale, "language": job.get("localeName", locale)}.items():
            label = label.replace("{{" + key + "}}", value)
        size = max(14, round(min(width, height) * .045))
        parts = label.split("||") if content == "text" else [label]
        if len(parts) == 2:
            half = (span - 12) // 2
            text_block(parts[0].strip(), left, header_y, half, size, foreground, "left")
            text_block(parts[1].strip(), left + half + 12, header_y, half, size, foreground, "right")
        else:
            text_block(label, left, header_y, span, size, foreground, header.get("align", "center"))
    elif not design and reference:
        text_block(job["time"], left, 36, span, 30, foreground)

    quote = job["quote"]
    align = design.get("body_align", "auto")
    if align == "auto":
        align = "right" if rtl else "left"
    bold = design.get("font_weight") == "bold"
    low, high = 8, design.get("max_font_size", 160) // 2
    size = 16
    while low <= high:
        mid = (low + high) // 2
        candidate = mid * 2
        face = font(candidate, bold)
        rows = lines(quote, face, span)
        if len(rows) * line_height(face, candidate, .12) <= limit:
            size = candidate
            low = mid + 1
        else:
            high = mid - 1
    face = font(size, bold)
    rows = lines(quote, face, span)
    step = line_height(face, size, .12)
    while len(rows) * step > limit and len(quote) > 1:
        quote = quote[:-25].rstrip() + "…" if len(quote) > 25 else "…"
        rows = lines(quote, face, span)
        if quote == "…":
            break
    needle = job.get("highlight", "")
    match = re.search(re.escape(needle), quote, re.IGNORECASE) if needle else None
    cursor, y = 0, top
    for row in rows:
        start = quote.find(row, cursor)
        start = cursor if start < 0 else start
        w = measure(row, face)
        x = left if align == "left" else left + span - w if align == "right" else left + (span - w) / 2
        # Custom files contain one face. Approximate bold with a small stroke,
        # matching the browser's synthesized weight for regular web fonts.
        stroke = max(1, round(size / 40)) if bold and custom_path else 0
        draw.text((x, y), visual(row), font=face, fill=ink, anchor="lt",
                  stroke_width=stroke, stroke_fill=ink, **direction)
        if match:
            a, b = max(0, match.start() - start), min(len(row), match.end() - start)
            if a < b:
                # Clip a second rendering so contextual shaping stays intact.
                if rtl:
                    x1, x2 = x + w - measure(row[:b], face), x + w - measure(row[:a], face)
                else:
                    x1, x2 = x + measure(row[:a], face), x + measure(row[:b], face)
                layer = Image.new("RGB", image.size, background)
                layer_draw = ImageDraw.Draw(layer)
                layer_draw.text((x, y), visual(row), font=face, fill=highlight, anchor="lt",
                                stroke_width=stroke, stroke_fill=highlight, **direction)
                mask = Image.new("L", image.size)
                ImageDraw.Draw(mask).rectangle((round(x1), y, round(x2), y + step), fill=255)
                # Preserve existing pixels outside the glyphs.
                glyphs = Image.new("L", image.size)
                ImageDraw.Draw(glyphs).text((x, y), visual(row), font=face, fill=255, anchor="lt",
                                            stroke_width=stroke, stroke_fill=255, **direction)
                from PIL import ImageChops
                image.paste(layer, mask=ImageChops.multiply(mask, glyphs))
        cursor, y = start + len(row), y + step
        if y > top + limit:
            break

    title, author = job.get("title", ""), job.get("author", "")
    credit = ", ".join(filter(None, (title, author)))
    if design:
        style = attribution.get("style")
        values = (author, title) if style == "author_title" else (title, author) if style == "title_author" else (credit,) if style == "inline" else (author,) if style == "author" else (title,) if style == "title" else ()
        for index, value in enumerate(values):
            text_block(value, left, height * (.82 + index * .055), span, max(14, round(min(width, height) * .05)),
                       foreground, attribution.get("align", "right"), max_height=height * .055)
    elif reference:
        for index, value in enumerate((author, title)):
            text_block(value, left, (602 if landscape else 825) + index * 48, span, 30, foreground, "right", max_height=48)
    else:
        style = job.get("footerStyle", "inline")
        if style in ("centered", "split"):
            draw.line((left, 861, left + span, 861), fill=ink, width=1)
        if style == "stacked":
            text_block(title, left, 867, span, 27, foreground, "left", max_height=40)
            text_block(author, left, 908, span, 22, ink, "left", max_height=45)
        elif style == "centered":
            text_block(credit, left, 880, span, 24, foreground, max_height=75)
            text_block(locale + "   ·   " + job["time"], left, 978, span, 18, ink)
        elif style == "split":
            text_block(job["time"], left, 882, 150, 28, foreground, "left")
            text_block(locale, left, 928, 150, 17, ink, "left")
            text_block(title, left + 168, 881, span - 168, 24, foreground, "right", max_height=45)
            text_block(author, left + 168, 927, span - 168, 20, ink, "right", max_height=45)
        elif credit:
            text_block("—" + credit, left, height * .86, span, 25, foreground, "right", max_height=65)
    image.save(job["path"])
