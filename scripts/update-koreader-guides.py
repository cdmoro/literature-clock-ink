"""Generate the e-reader installation guide in each documentation language."""
import json
import runpy
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text(encoding="utf-8"))
notes = json.loads((root / "scripts/koreader-guide-notes.json").read_text(encoding="utf-8"))
assert set(languages) == set(notes)
multiple = json.loads((root / "scripts/multiple-clocks-notes.json").read_text(encoding="utf-8"))
assert set(languages) == set(multiple)
multiple_section = runpy.run_path(str(root / "scripts/update-multiple-clocks-guides.py"))["section"]
devices = json.loads((root / "device-profiles.json").read_text(encoding="utf-8"))
profiles = [profile for key, profile in devices.items() if not key.startswith("waveshare-")]
device_list = "\n".join(
    f"- {profile['name']} · {profile['width']} × {profile['height']}"
    for profile in profiles
)

for code, entry in languages.items():
    folder = docs / entry["route"] if entry["route"] else docs
    prefix = "/" + entry["route"] if entry["route"] else ""
    intro, limit, example_title = notes[code]
    kindle_guide = (folder / "guide/kindle.md").read_text(encoding="utf-8")
    kindle_body = kindle_guide.split("\n", 1)[1].lstrip()
    kindle_body = "\n".join(
        "#" + line if line.startswith("## ") else line
        for line in kindle_body.split("\n")
    )
    page = f"""# E-reader

{intro}

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

{device_list}

## {example_title}

{limit}

{kindle_body}

<a id="install-multiple-clocks"></a>

{multiple_section(code)}
"""
    (folder / "guide/ereader.md").write_text(page, encoding="utf-8")
    # Keep previously published links usable.
    (folder / "guide/koreader.md").write_text(
        f"# E-reader\n\n[E-reader]({prefix}/guide/ereader)\n", encoding="utf-8"
    )
