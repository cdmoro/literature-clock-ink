"""Local assets used by the preview and image generator."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from PIL import Image
import struct

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / ".cache" / "design-assets"
TEXTURES = ROOT / "assets" / "textures"
GOOGLE_PRESETS = tuple(json.loads((ROOT / "google-font-presets.json").read_text(encoding="utf-8")))
BACKGROUNDS = ("plain", "paper", "lines", "dots", "botanical", "waves", "landscape")
BORDERS = ("none", "thin", "rounded", "double", "ornament", "deco")
PAPER_TILE_SIZE = 128


def save_asset(data, kind):
    if kind == "font":
        if data[:4] not in (bytes.fromhex("00010000"), b"OTTO", b"true"):
            raise ValueError("Elegí una fuente TTF u OTF.")
        import io
        from PIL import ImageFont
        ImageFont.truetype(io.BytesIO(data), 16)
        ext = ".otf" if data[:4] == b"OTTO" else ".ttf"
    elif kind == "photo":
        import io
        with Image.open(io.BytesIO(data)) as image:
            if image.format not in ("PNG", "JPEG", "WEBP") or image.width * image.height > 25000000:
                raise ValueError("Usá una foto PNG, JPEG o WebP de hasta 25 megapíxeles.")
            image.verify()
        ext = ".image"
    else:
        raise ValueError("Tipo de archivo desconocido.")
    key = hashlib.sha256(data).hexdigest()
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / (key + ext)).write_bytes(data)
    return key


def asset_path(key, kind):
    if not isinstance(key, str) or not re.fullmatch(r"[a-f0-9]{64}", key):
        raise ValueError("Identificador de archivo inválido.")
    for ext in ((".ttf", ".otf") if kind == "font" else (".image",)):
        path = ASSETS / (key + ext)
        if path.is_file():
            return path
    raise ValueError("No se encontró el archivo local. Volvé a agregarlo.")


@lru_cache(maxsize=64)
def google_font(name):
    key = hashlib.sha256(name.encode()).hexdigest()
    ASSETS.mkdir(parents=True, exist_ok=True)
    path = ASSETS / ("google-" + key + ".ttf")
    if not path.exists():
        import sys
        print(f"Descargando fuente de Google Fonts: {name}…", file=sys.stderr, flush=True)
        url = "https://fonts.googleapis.com/css?" + urlencode({"family": name})
        try:
            with urlopen(Request(url, headers={"User-Agent": "Python-urllib"}), timeout=20) as response:
                css = response.read().decode()
            urls = re.findall(r"url\((https://[^)]+)\)", css)
            if not urls:
                raise ValueError("Google Fonts no encontró la fuente.")
            # The legacy CSS response normally supplies a complete TrueType font.
            with urlopen(urls[-1], timeout=30) as response:
                data = response.read()
            import io
            from PIL import ImageFont
            ImageFont.truetype(io.BytesIO(data), 16)
            path.write_bytes(data)
        except Exception as exc:
            raise ValueError("No se pudo descargar la fuente de Google. Revisá la conexión y el nombre.") from exc
    return path


@lru_cache(maxsize=128)
def coverage(path):
    """Read Unicode cmap formats 4 and 12 from an OpenType font."""
    data = Path(path).read_bytes()
    u16 = lambda pos: struct.unpack_from(">H", data, pos)[0]
    u32 = lambda pos: struct.unpack_from(">I", data, pos)[0]
    try:
        tables = u16(4)
        cmap = next(u32(12 + i * 16 + 8) for i in range(tables)
                    if data[12 + i * 16:16 + i * 16] == b"cmap")
        result = set()
        for i in range(u16(cmap + 2)):
            record = cmap + 4 + i * 8
            platform, encoding = u16(record), u16(record + 2)
            if platform != 0 and not (platform == 3 and encoding in (1, 10)):
                continue
            sub = cmap + u32(record + 4)
            fmt = u16(sub)
            if fmt == 12:
                for j in range(u32(sub + 12)):
                    pos = sub + 16 + 12 * j
                    first, last, glyph = u32(pos), u32(pos + 4), u32(pos + 8)
                    if last > 0x10ffff:
                        raise ValueError("Mapa de caracteres inválido.")
                    result.update(range(first + (glyph == 0), last + 1))
            elif fmt == 4:
                count = u16(sub + 6) // 2
                ends = sub + 14
                starts = ends + count * 2 + 2
                deltas = starts + count * 2
                offsets = deltas + count * 2
                for j in range(count):
                    start, end = u16(starts + 2*j), u16(ends + 2*j)
                    delta, offset = u16(deltas + 2*j), u16(offsets + 2*j)
                    for char in range(start, min(end + 1, 0xffff)):
                        glyph = ((char + delta) & 0xffff) if not offset else u16(offsets + 2*j + offset + 2*(char-start))
                        if offset and glyph:
                            glyph = (glyph + delta) & 0xffff
                        if glyph:
                            result.add(char)
        return frozenset(result)
    except (StopIteration, struct.error, IndexError) as exc:
        raise ValueError("No se pudo leer el mapa de caracteres de la fuente.") from exc


def missing_chars(path, text):
    cmap = coverage(str(path))
    return sorted({c for c in text if not c.isspace() and not __import__("unicodedata").category(c).startswith("C") and ord(c) not in cmap})


def resolve_font(spec):
    if not spec:
        return None
    return google_font(spec["value"]) if spec["source"] == "google" else asset_path(spec["value"], "font")

@lru_cache(maxsize=12)
def texture_mask(name, width, height, frame=False):
    """Resize the shared line art for the renderer without modifying the source."""
    from PIL import ImageOps
    allowed = ("ornament", "deco") if frame else BACKGROUNDS[1:]
    if name not in allowed:
        raise ValueError("Textura desconocida.")
    with Image.open(TEXTURES / (name + ".png")) as source:
        alpha = source.getchannel("A") if "A" in source.getbands() else source.convert("L")
        size = (width, height)
        if name == "paper" and not frame:
            if alpha.size != (PAPER_TILE_SIZE, PAPER_TILE_SIZE):
                alpha = alpha.resize((PAPER_TILE_SIZE, PAPER_TILE_SIZE), Image.Resampling.LANCZOS)
            tile = Image.new("L", size)
            for y in range(0, height, alpha.height):
                for x in range(0, width, alpha.width):
                    tile.paste(alpha, (x, y))
            return tile
        return alpha.resize(size, Image.Resampling.LANCZOS) if frame else ImageOps.fit(
            alpha, size, method=Image.Resampling.LANCZOS)
