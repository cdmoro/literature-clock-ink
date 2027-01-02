"""Build the KOReader plugin and two basic text clock ZIPs per language."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import clock
from text_clock import export_project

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

def build_plugin(out, v):
    archive = out / f"literatureclock-koplugin-v{v}.zip"
    (out / "literatureclock-koplugin.zip").unlink(missing_ok=True)
    for stale_archive in out.glob("literatureclock-koplugin-v*.zip"):
        if stale_archive != archive:
            stale_archive.unlink()
    with tempfile.TemporaryDirectory(prefix="literatureclock-plugin-") as temp:
        folder = Path(temp) / "literatureclock.koplugin"
        clock.copy_koreader_plugin(folder)
        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=6) as z:
            for file in sorted(folder.rglob("*")):
                if file.is_file():
                    z.write(file, (Path(folder.name) / file.relative_to(folder)).as_posix())
            z.write(ROOT / "kindle/plugin-readme.txt", "README.txt")
    return archive

def write_checksums(out, archives):
    (out / "SHA256SUMS").write_text(
        "".join(f"{checksum(p)}  {p.name}\n" for p in archives), encoding="utf-8")

def build_text_package(out, version_number, project, locale, quote_set):
    single = dict(project, languages={"mode": "single", "locales": [locale]})
    quote_label = "one-quote" if quote_set == "one" else "all-quotes"
    archive = out / f"literary-clock-text-v{version_number}-{locale}-{quote_label}.zip"
    with tempfile.TemporaryDirectory(prefix="literary-clock-text-") as temp:
        folder = Path(temp) / "LiteratureClock" / locale
        export_project(folder, single, quote_set)
        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=6) as z:
            for file in sorted(folder.iterdir()):
                z.write(file, f"LiteratureClock/{locale}/" + file.name)
            z.writestr("README.txt",
                       "Literary Clock Text\n\nCopy LiteratureClock/ to Kindle storage.\n"
                       "Install the separate literatureclock-koplugin ZIP, restart KOReader, "
                       "and open Literature Clock. The clock keeps supported devices awake "
                       "while running.\n\nEach ZIP contains one language. To make a multilingual "
                       "clock, copy another language's locale JSON into this clock's folder "
                       "beside manifest.json. The plugin discovers it on reopening. To use "
                       "separate clocks, keep each language ZIP in its own folder.\n")
    return archive

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "releases/basic.json")
    parser.add_argument("--out", type=Path, default=ROOT / "release-assets")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--plugin-only", action="store_true", help="Build only the KOReader plugin ZIP")
    parser.add_argument("--plugin-folder", type=Path,
                        help="Copy only literatureclock.koplugin to this destination")
    args = parser.parse_args()
    v = version()
    if args.plugin_folder:
        clock.copy_koreader_plugin(args.plugin_folder / "literatureclock.koplugin")
        print(args.plugin_folder / "literatureclock.koplugin")
        return
    project = clock.config.load(args.config, clock.LOCALES)
    locales = project["languages"]["locales"]
    print(json.dumps({"version": v, "plugin": f"literatureclock-koplugin-v{v}.zip",
                      "locales": [] if args.plugin_only else locales,
                      "quote_sets": [] if args.plugin_only else ["one", "all"],
                      "text_packages": 0 if args.plugin_only else len(locales) * 2},
                     ensure_ascii=False, indent=2), flush=True)
    if args.dry_run:
        return
    args.out.mkdir(parents=True, exist_ok=True)
    archives = [build_plugin(args.out, v)]
    if args.plugin_only:
        write_checksums(args.out, archives)
        return
    for locale in locales:
        for quote_set in ("one", "all"):
            archives.append(build_text_package(args.out, v, project, locale, quote_set))
    write_checksums(args.out, archives)

if __name__ == "__main__":
    main()
