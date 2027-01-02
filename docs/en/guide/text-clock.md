# Text clock for KOReader

In the [designer](/en/design-your-clock), choose Text for KOReader, configure the clock and download it directly. You can download the clock, the plugin, or both with instructions. The combined ZIP contains `LiteratureClock/` and `koreader/plugins/`. Merge these with your existing folders to preserve other clocks and plugins.

The browser assembles the clock from published catalogues. The plugin has a fixed download for each version. This workflow requires no Python installation.

The text clock stores quotes in JSON and renders them in KOReader. The same Literature Clock plugin plays image and text clocks.

## Generate

```sh
python3 clock.py --header time_language --attribution author_title generate --format text --quote-set one --locales es-ES
```

One quote per minute is the default. Use `--quote-set all` to retain alternatives. With multiple locales, KOReader chooses a language at random each minute. The controls let you fix a language or return to Random. The selector is hidden for single-language clocks.

```sh
python3 clock.py --header language --attribution title --body-align left generate --format text --locales es-ES en-US
```

Attribution accepts `title_author`, `author_title`, `inline`, `title`, `author`, and `none`. The [designer](/en/design-your-clock) also configures the header, time format, alignment, theme, and colors.

Text uses fonts available to KOReader. Decorative backgrounds, borders, and custom fonts from the image renderer are currently unsupported.

## Install

Copy `LiteratureClock/` to Kindle storage and `literatureclock.koplugin/` to `koreader/plugins/`. Restart KOReader and open Literature Clock. To keep an existing clock, place the new catalogue under `LiteratureClock/name/`.

The plugin can keep supported devices awake while the clock runs. Toggle this in the clock controls. Pausing or exiting releases the request. This uses more battery.

To use the selected Literature Clock on KOReader's sleep screen, enable **Clock on sleep screen** in the KOReader main menu. The clock is rendered when the device enters sleep and stays still until the next wake and sleep cycle. The first installed clock is used until you open another clock, which becomes the selected one.

Release text packages contain `LiteratureClock/`. Download the separate KOReader plugin as well.
