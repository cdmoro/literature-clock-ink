# Command line options

This page explains the options for clock.py. Keep option names and values unchanged in the terminal.

```sh
python3 clock.py generate --locales en-GB
```

## Screen and layout

`--device` selects a device profile (run `devices` to list profiles). `--layout vertical|horizontal` sets orientation; `--width` and `--height` set custom dimensions. `--body-align auto|left|center|right` aligns the quote, and `--font-weight regular|bold` sets its weight. `--header` chooses header content; `--header-text` sets custom text with `{{time}}`, `{{locale}}`, and `{{language}}`; `--header-align` sets alignment. `--attribution` and `--attribution-align` control title and author display.

## Fonts

Use `--font serif|sans|monospace`, `--google-font` with a Google Fonts family name, or `--local-font` with a local TTF/OTF path. The two custom-font options are mutually exclusive. Google Fonts needs an internet connection for its first download.

## Background, border, and colour

`--background-style` selects a built-in style (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` uses a local PNG, JPEG, or WebP image (up to 10 MB and 25 megapixels). `--border` selects a border. `--theme light|dark` and `--display mono|color` set the palette; `--text-color`, `--highlight-color`, and `--background-color` set custom colours.

## Languages and generation

`--locales` accepts one or more language codes or `all`; `--mode single|fixed|rotate` selects one fixed language or rotation. `--out` sets the output folder and `--clock-name` the clock name. `--overwrite` replaces existing images. `--no-review` skips the sample review. Put `--include-unsafe` and `--config` before the subcommand.

If `--locales` is omitted and the project file uses automatic selection, the system locale is used when supported; otherwise British English (`en-GB`) is used.

`--footer-style` is a legacy compatibility option for older designs.

## Other commands

`sample` creates one image; `preview` opens the interactive preview (`--port` changes the port). `export` exports the catalogue, `frame` prints an image path, `devices` and `languages` list profiles and languages, and `validate` prints the settings.

Subcommand options: `sample` accepts `--out` and `--time`; `preview` accepts `--port`; `export` accepts `--out`; `frame` requires `--time` and accepts `--dir`.

```sh
python3 clock.py generate --locales en-GB
```
