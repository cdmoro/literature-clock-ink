# Command line options

`clock.py` accepts general options before the subcommand. Subcommand options go after `generate`, `sample`, `export`, or `frame`.

```sh
python3 clock.py [design options] generate [generation options]
```

The web designer configures and downloads text clocks for KOReader. This reference covers advanced CLI options, including image generation.

## Screen and layout

| Option | Values or usage | Effect |
| --- | --- | --- |
| `--device` | A profile such as `paperwhite-1`, `kobo-clara-bw`, or `pocketbook-era` | Uses the device dimensions. Run `python3 clock.py devices` to list profiles. |
| `--layout` | `vertical` or `horizontal` | Image orientation. |
| `--width`, `--height` | Integers from 200 to 4096 | Custom dimensions, used instead of `--device`. |
| `--body-align` | `auto`, `left`, `center`, `right` | Quote alignment. `auto` follows the language direction. |
| `--font-weight` | `regular` or `bold` | Quote weight. |
| `--header` | `none`, `time`, `locale`, `language`, `time_locale`, `time_language`, or `text` | Header content. |
| `--header-text` | Text; supports `{{time}}`, `{{locale}}`, `{{language}}`, and one `||` separator | Custom header text. Use with `--header text`. |
| `--header-align` | `left`, `center`, `right` | Header alignment. |
| `--attribution` | `none`, `title_author`, `author_title`, `inline`, `author`, `title` | Title and author presentation. `author` shows only the author; `title` shows only the book. |
| `--attribution-align` | `left`, `center`, `right` | Attribution alignment. |
| `--footer-style` | Legacy style | Compatibility option for older designs. |

Example with custom dimensions and a custom header:

```sh
python3 clock.py --width 800 --height 1200 --header text --header-text='Time: {{time}}' generate --locales en-US
```

## Fonts

| Option | Usage |
| --- | --- |
| `--font` | `serif`, `sans`, or `monospace`. |
| `--google-font` | A Google Fonts family name, for example `--google-font "Source Serif 4"`. An internet connection is needed for the first download. |
| `--local-font` | Path to a locally installed `.ttf` or `.otf` file. |

`--google-font` and `--local-font` are mutually exclusive. When using a custom font, omit `--font`.

## Background, border, and color

| Option | Values or usage | Effect |
| --- | --- | --- |
| `--background-style` | `plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape` | Built-in background. |
| `--background-photo` | Path to a PNG, JPEG, or WebP file | Uses a local image as the background. Images may be up to 10 MB and 25 megapixels. |
| `--border` | `none`, `thin`, `double`, `ornament`, `deco` | Image border. |
| `--theme` | `light` or `dark` | Monochrome palette. |
| `--display` | `mono` or `color` | Display type. |
| `--text-color`, `--highlight-color`, `--background-color` | Hex colors, for example `'#17365d'` | Custom colors, used with `--display color`. |

Example with a custom photo:

```sh
python3 clock.py --background-photo ./background.jpg --background-style plain generate --locales en-US
```

## Languages and generation

| Option | Values or usage | Effect |
| --- | --- | --- |
| `--locales` | One or more codes such as `en-US es-ES`, or `all` | Languages to generate. |
| `--mode` | `single`, `fixed`, or `rotate` | One fixed language or rotation across several. `fixed` is equivalent to `single`. |
| `--out` | A folder inside `images/` | Output folder. |
| `--clock-name` | Clock name | Stores this clock inside `LiteratureClock/clocks/`. |
| `--overwrite` | No value | Replaces existing images. |
| `--no-review` | No value | Skips the sample review. By default, `generate` opens a sample and waits for confirmation. |
| `--include-unsafe` | Before the subcommand | Includes quotes marked as not suitable for all audiences. |
| `--config` | JSON path | Loads another project file instead of `project.json`. |

If you omit `--locales` and the project file uses automatic selection, the system locale is used when supported. Otherwise, British English (`en-GB`) is used. Set another locale in `project.json` or with `--locales` to choose it explicitly.

```sh
python3 clock.py generate --locales en-US es-ES --mode rotate --out collection
```

## Other subcommands

- `python3 clock.py sample --locales en-US --time 12:00 --out samples` creates a sample in the chosen folder. `--time` uses `HH:MM` format.
- `python3 clock.py preview` opens the interactive local preview. Use `--port` to change the port (default `8765`).
- `python3 clock.py export --out catalogue.json` exports the quote catalogue.
- `python3 clock.py frame --time 12:00 --dir collection/LiteratureClock` prints an image path. `--dir` is optional and selects the image folder.
- `python3 clock.py devices` and `python3 clock.py languages` list profiles and languages.
- `python3 clock.py validate` prints the resolved configuration.

To see every option available in your installation, run `python3 clock.py --help` and `python3 clock.py generate --help`.
