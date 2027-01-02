# Text clock for KOReader

Design and download a text clock for KOReader. No Python is needed.

In the [clock designer](/en-GB/design-your-clock), choose “Text for KOReader”, configure the clock and download it. You can download the clock, the plugin, or both with setup instructions. The combined ZIP contains `LiteratureClock/` and `koreader/plugins/`.

The text clock stores quotes in JSON files and KOReader renders them. With multiple languages, KOReader picks a language at random each minute; you can choose a fixed language in the clock controls. You can use one language or several.

## Installation

Copy `LiteratureClock/` to Kindle storage and `literatureclock.koplugin/` to `koreader/plugins/`. Restart KOReader and open Literature Clock. To keep an existing clock, place the new catalogue under `LiteratureClock/name/`.

To show the selected clock on KOReader’s sleep screen, enable **Clock on sleep screen** in the KOReader main menu. The plugin renders the clock as the device enters sleep; the image stays still until the next wake and sleep cycle. It uses the first installed clock until you open another one, which then becomes selected.

Released text packages contain `LiteratureClock/`. Download the separate KOReader plugin as well.
