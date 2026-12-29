"""Build one downloadable ZIP per language from the basic release profile."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import clock

def version():
    value = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", value):
        raise ValueError("VERSION debe contener una versión como 0.1.0")
    return value

def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "releases/basic.json")
    parser.add_argument("--out", type=Path, default=ROOT / "release-assets")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    v = version()
    project = clock.config.load(args.config, clock.LOCALES)
    locales = project["languages"]["locales"]
    print(json.dumps({"version": v, "locales": locales, "images": 1440 * len(locales),
                      "design": project["design"]}, ensure_ascii=False, indent=2), flush=True)
    if args.dry_run:
        return
    args.out.mkdir(parents=True, exist_ok=True)
    archives = []
    clock.IMAGE_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="release-", dir=clock.IMAGE_ROOT) as temp:
        for locale in locales:
            single = dict(project, languages={"mode": "single", "locales": [locale]})
            folder = Path(temp) / locale
            clock.generate(single, folder)
            name = f"literary-clock-ink-v{v}-{locale}"
            archive = args.out / (name + ".zip")
            with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=6) as z:
                for file in sorted(folder.rglob("*")):
                    if file.is_file():
                        z.write(file, str(Path(name) / file.relative_to(folder)))
                z.writestr(name + "/README.txt",
                           "Literature Clock Ink\n\n"
                           "Copy LiteraryClock to the Kindle storage root.\n"
                           "Copy literaryclock.koplugin to the KOReader plugins folder.\n"
                           "Restart KOReader and select Literature Clock.\n"
                           "See LiteraryClock/manifest.json and the Kindle guide for details.\n")
            if archive.stat().st_size >= 2 * 1024**3:
                archive.unlink()
                raise ValueError("El ZIP supera el límite de 2 GiB de GitHub Releases")
            archives.append(archive)
            # Free space before generating the next language.
            import shutil
            shutil.rmtree(folder)
    (args.out / "SHA256SUMS").write_text(
        "".join(f"{checksum(p)}  {p.name}\n" for p in archives), encoding="utf-8")

if __name__ == "__main__":
    main()
