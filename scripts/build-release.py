"""Build the KOReader plugin and one basic image ZIP per language."""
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

def build_plugin(out, v):
    archive = out / f"literatureclock-koplugin-v{v}.zip"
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
                      "images": 0 if args.plugin_only else sum(
                          sum(clock.variant_counts(loc, project["include_unsafe"])) for loc in locales),
                      "design": project["design"]}, ensure_ascii=False, indent=2), flush=True)
    if args.dry_run:
        return
    args.out.mkdir(parents=True, exist_ok=True)
    archives = [build_plugin(args.out, v)]
    if args.plugin_only:
        write_checksums(args.out, archives)
        return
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
                           "Copy LiteratureClock to the Kindle storage root.\n"
                           "Copy literatureclock.koplugin to the KOReader plugins folder.\n"
                           "Restart KOReader and select Literature Clock.\n"
                           "See LiteratureClock/manifest.json and the Kindle guide for details.\n")
            if archive.stat().st_size >= 2 * 1024**3:
                archive.unlink()
                raise ValueError("El ZIP supera el límite de 2 GiB de GitHub Releases")
            archives.append(archive)
            # Free space before generating the next language.
            import shutil
            shutil.rmtree(folder)
    write_checksums(args.out, archives)

if __name__ == "__main__":
    main()
