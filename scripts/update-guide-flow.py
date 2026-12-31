"""Generate the entry point and the local generation guides."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text(encoding="utf-8"))
labels = json.loads((root / "scripts/guide-flow-labels.json").read_text(encoding="utf-8"))
generation_labels = json.loads((root / "scripts/generation-labels.json").read_text(encoding="utf-8"))
intros = json.loads((root / "scripts/home-intros.json").read_text(encoding="utf-8"))
assert set(languages) == set(labels) == set(intros)
assert set(languages) == set(generation_labels)

for code, entry in languages.items():
    route, ui, guide = entry["route"], entry["ui"], entry["guide"]
    folder = docs / route if route else docs
    prefix = "/" + route if route else ""
    start, environment, generate, choices, next_step, terminal = labels[code]
    base_title, base_note, custom_title = generation_labels[code]
    review_note = guide.get("review", "Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.")
    _, _, _, custom, ready, _ = intros[code]
    pages = {
        "start": f"""# {start}

<StartOptions lang="{code}" />
""",
        "environment": f"""# {environment}

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

{guide["setup"]}

{terminal}

Windows · PowerShell

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
```

macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

[{generate}]({prefix}/guide/generate)
""",
        "generate": f"""# {generate}

## {base_title}

{base_note}

{review_note}

```sh
python3 clock.py generate --locales {code}
```

## {custom_title}

[{ui["designClock"]}]({prefix}/design-your-clock)

{guide["generate"]}

<a id="interactive-preview"></a>

## {ui["preview"]}

{guide["preview"]}

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
""",
        "preview": f"""# {ui["preview"]}

[{generate}]({prefix}/guide/generate#interactive-preview)
""",
    }
    for slug, content in pages.items():
        (folder / "guide" / f"{slug}.md").write_text(content, encoding="utf-8")
