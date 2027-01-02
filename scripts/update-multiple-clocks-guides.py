"""Generate the multiple-clock guide in each documentation language."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text(encoding="utf-8"))
notes = json.loads((root / "scripts/multiple-clocks-notes.json").read_text(encoding="utf-8"))
assert set(languages) == set(notes)

def section(code):
    title, install, intro, generate, copy, names, select = notes[code]
    return f"""## {title}

{intro}

1. {generate}

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. {copy}

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. {names}

4. {select}
"""


if __name__ == "__main__":
    for code, entry in languages.items():
        folder = docs / entry["route"] if entry["route"] else docs
        prefix = "/" + entry["route"] if entry["route"] else ""
        title = notes[code][0]
        (folder / "guide/multiple-clocks.md").write_text(
            f"# {title}\n\n[{title}]({prefix}/guide/ereader#install-multiple-clocks)\n",
            encoding="utf-8",
        )
