# Literature Clock Ink

Literature Clock Ink creates literary clocks for e-readers. It includes a browser-based designer for KOReader text clocks, a Python CLI for image clocks and catalogues, and an experimental KOReader plugin that displays both formats.

## Try the designer

Open the [clock designer](https://cdmoro.github.io/literature-clock-ink/). It builds a text clock in your browser from the published quote catalogues. You can choose languages, one quote per minute or all available quotes, layout, theme, typography, and presentation options, then download the clock with the KOReader plugin and setup instructions. The browser does not need Python, and the site does not generate image clocks.

The plugin also lets you adjust text presentation while the clock is open. A custom font selected in the designer must be installed on the e-reader for KOReader to use it; otherwise, the plugin falls back to an available font. Serif, sans-serif, and monospace choices are available as generic alternatives.

## Requirements

- Python 3.9 or later for the CLI and release tools
- Node.js 22 or later to develop or build the website
- Dependencies from `requirements.txt` for Python features

## Install and run the CLI

On macOS or Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 clock.py validate
python3 clock.py sample --locales en-US
```

On Windows PowerShell:

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python clock.py validate
python clock.py sample --locales en-US
```

Generate an image clock with the CLI:

```sh
python3 clock.py generate --locales en-US
```

The CLI can generate one image for each quote, create a rotating collection, export text catalogues, and render previews. Use `python3 clock.py --help` and `python3 clock.py generate --help` for the available options. The [CLI guide](docs/en/guide/cli.md) covers layouts, screen profiles, fonts, backgrounds, colors, and output settings.

## KOReader

Install the `LiteratureClock/` folder at the root of Kindle storage and copy `literatureclock.koplugin/` to KOReader's `plugins` folder. Restart KOReader and open Literature Clock. The [text clock guide](docs/en/guide/text-clock.md) explains browser downloads, CLI generation, font availability, and plugin controls. The [e-reader guide](docs/en/guide/ereader.md) describes supported targets and current limitations.

The plugin is experimental and still needs validation on physical e-reader hardware. Keep Alive is supported on compatible devices and can use additional battery while enabled.

## Releases and downloads

`VERSION` controls releases. Updating it on `main` starts the release workflow. The workflow skips a version that already exists, and publishes per-language text clock ZIPs in `one-quote` and `all-quotes` variants, a versioned KOReader plugin ZIP, and `SHA256SUMS`. The website reads `VERSION` during its build and links to the matching plugin ZIP.

GitHub Pages builds and deploys the static designer when a release is published. The site assembles personalized text-clock ZIPs in the browser, so no per-user build runs on the server. Image-clock generation remains available through the CLI.

To preview the release package locally:

```sh
python3 scripts/build-release.py --dry-run
python3 scripts/build-release.py --out release-assets
```

See [CONTRIBUTING-releases.md](CONTRIBUTING-releases.md) for the release process.

## Develop the website

```sh
npm ci
python3 -m pip install -r requirements.txt
npm run docs:dev
```

Build and preview the static site:

```sh
npm run docs:build
npm run docs:preview
```

The build prepares quote catalogues and visual assets in `docs/public/clock-downloads/`, then compiles VitePress to `docs/.vitepress/dist/`. To match the GitHub Pages project path locally, set `DOCS_BASE=/literary-clock-ink/` when building.

## Project structure

- `clock.py` and `text_clock.py`: CLI, image rendering, and text catalogue generation
- `kindle/`: KOReader plugin and Kindle support files
- `docs/`: VitePress designer and localized user guides
- `scripts/`: website and release build tools
- `releases/basic.json`: languages and configuration used for release packages
- `VERSION`: release version

Quote text, translations, and fonts retain their respective rights. The project has not selected a license for its code.
