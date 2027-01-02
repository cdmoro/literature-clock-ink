"""Write localized home pages and download introductions."""
import json
import shutil
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text(encoding="utf-8"))
intros = json.loads((root / "scripts/home-intros.json").read_text(encoding="utf-8"))
cards = json.loads((root / "scripts/home-cards.json").read_text(encoding="utf-8"))
flow = json.loads((root / "scripts/guide-flow-labels.json").read_text(encoding="utf-8"))
groups = json.loads((root / "scripts/navigation-groups.json").read_text(encoding="utf-8"))
plugin_notes = json.loads((root / "scripts/release-plugin-notes.json").read_text(encoding="utf-8"))
assert set(languages) == set(intros) == set(cards) == set(flow) == set(groups)
assert set(languages) == set(plugin_notes)
release_url = "https://github.com/cdmoro/literature-clock-ink/releases"
repository_url = "https://github.com/cdmoro/literature-clock-ink"
home_images = docs / "public/home"
home_images.mkdir(parents=True, exist_ok=True)

for code, entry in languages.items():
    route, ui = entry["route"], entry["ui"]
    folder = docs / route if route else docs
    prefix = "/" + route if route else ""
    title, tagline, heading, custom, ready, install = intros[code]
    quote = lambda value: json.dumps(value, ensure_ascii=False)
    if "--releases-only" not in sys.argv:
        shutil.copyfile(root / "samples" / f"{code}.png", home_images / f"{code}.png")
        home = f"""---
layout: home
hero:
  name: Literature Clock Ink
  tagline: {quote(tagline)}
  image:
    src: /home/{code}.png
    alt: {quote(title)}
  actions:
    - theme: brand
      text: {quote(flow[code][0])}
      link: {prefix}/guide/start
    - theme: alt
      text: GitHub
      link: {repository_url}
features:
"""
        destinations = [
            ("🎨", "design-your-clock", ui["designClock"]),
            ("🌐", "guide/releases", ui["releases"]),
            ("📁", "guide/ereader", groups[code][1]),
        ]
        for (card_title, detail), (icon, path, link_text) in zip(cards[code], destinations):
            home += (
                f"  - icon: {quote(icon)}\n"
                f"    title: {quote(card_title)}\n    details: {quote(detail)}\n"
                f"    link: {prefix}/{path}\n    linkText: {quote(link_text)}\n"
            )
        home += "---\n"
        (folder / "index.md").write_text(home, encoding="utf-8")
    if "--home-only" in sys.argv:
        continue

    download = f"""# {ui["releases"]}

{ui["downloadSteps"]}

## {ui["designClock"]}

[{ui["designClock"]}]({prefix}/design-your-clock)

## {ui["releases"]} · {ui["select"]}

[GitHub Releases · {ui["releases"]}]({release_url})

{ui.get("multilingualTip", "")}

## {plugin_notes[code][0]}

{plugin_notes[code][1]}

\u0060\u0060\u0060text
literatureclock-koplugin-v<VERSION>.zip
\u0060\u0060\u0060

{ui["downloadMissing"]}

[{ui["designClock"]}]({prefix}/design-your-clock)

- [E-reader]({prefix}/guide/ereader)
"""
    (folder / "guide/releases.md").write_text(download, encoding="utf-8")
