# Literature Clock Text prototype

This standalone prototype is archived. Text playback was integrated into `kindle/koreader/literatureclock.koplugin`. For current setup and usage, see the [integrated text clock guide](../../docs/en/guide/text-clock.md).

## Prototype setup

From the project root, generate the prototype data:

```sh
python3 scripts/export-text-clock.py \
  --output prototypes/koreader/literatureclocktext.koplugin/data \
  --mode rotate --locales en-US es-ES
```

For one language, use `--mode single --locales en-US`. Generated data is excluded from Git and can be recreated at any time. Quotes marked as unsuitable for all audiences are omitted by default, as they are for the image clock.

Copy the complete `literatureclocktext.koplugin` folder, including `data/`, to KOReader's `plugins/` directory. Restart KOReader and open **Literature Clock Text (prototype)** from the main menu. Tap the clock to pause, choose a language, switch back to automatic selection, or exit. The controls use Spanish when KOReader is set to Spanish and English otherwise.

## Data format

`data/manifest.json` contains the version, mode, and language order. Each `<locale>.json` file contains `HHMM` keys and lists of quote variants. A variant includes `quote`, `title`, `author`, `highlight`, and `fallback`. The exporter reuses quote selection, attribution, and fallback text from the project. Variant selection stays stable during a minute and can vary by day. In rotating mode, the language changes by minute of the day.

## Prototype limitations

- The header appears at the top, the quote is vertically centered, and attribution appears below.
- The quote uses gray `#5c5c5c`; the highlighted time uses black. Both use regular weight.
- The quote font shrinks to a minimum of 20 points. If it still does not fit, the text is shortened with an ellipsis while trying to preserve the time phrase.
- Automatic quote alignment is left for left-to-right scripts and right for Arabic and Hebrew. Header alignment is centered; title and author are right-aligned.
- There are no backgrounds or ornaments in this prototype.
- Font coverage and complex-script layout depend on KOReader and installed fonts. Arabic, Hebrew, and CJK need device testing.
- Long quotes may still overflow at the minimum size. Screen composition and e-ink refresh behavior need physical-device validation.

The prototype has no firmware or e-paper controller implementation.
