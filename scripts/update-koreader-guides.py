"""Generate the e-reader installation guide in each documentation language."""
import json
import runpy
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text(encoding="utf-8"))
notes = json.loads((root / "scripts/koreader-guide-notes.json").read_text(encoding="utf-8"))
assert set(languages) == set(notes)
intros = json.loads((root / "scripts/home-intros.json").read_text(encoding="utf-8"))
groups = json.loads((root / "scripts/navigation-groups.json").read_text(encoding="utf-8"))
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
    text_guide = "/guide/text-clock" if code == "es-ES" else "/en/guide/text-clock"
    page = f"""# E-reader

{intro}

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

{device_list}

## {entry['ui']['textClock']}

{intros[code][3]}

[{entry['ui']['textClock']}]({text_guide})

## {example_title}

{limit}

[{entry['ui']['kindle']}]({prefix}/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>{groups[code][0]}</summary>

{multiple_section(code)}

</details>
"""
    (folder / "guide/ereader.md").write_text(page, encoding="utf-8")
    # Keep previously published links usable.
    (folder / "guide/koreader.md").write_text(
        f"# E-reader\n\n[E-reader]({prefix}/guide/ereader)\n", encoding="utf-8"
    )
