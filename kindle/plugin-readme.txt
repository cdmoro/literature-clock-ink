Literature Clock Ink · KOReader plugin

1. Copy literatureclock.koplugin to koreader/plugins/ on the Kindle.
2. Merge the text clock's LiteratureClock/ folder into the Kindle storage root.
3. Restart KOReader and select Literature Clock.

Each language has two ready-to-install clock ZIPs: one-quote (smaller) and all-quotes (includes alternatives). The ZIP contains its folder under LiteratureClock/clocks/.
To combine languages, copy the second clock's locale JSON beside manifest.json
in the first clock's folder. The plugin discovers the extra language when opened.
Keep both folders if you prefer independent clocks.

Legacy image collections
------------------------

Basic image packages contain the clock images and configuration. Install the
plugin separately, then extract the selected package to the Kindle storage root.
The package creates a LiteratureClock/ folder with this structure:

LiteratureClock/
  player.conf
  es-ES/
    counts.txt
    0000.png
    0000-2.png
    0001.png
    ...
    2359.png

For a single language, player.conf contains two lines:
single
es-ES

Use the matching locale folder for your images. For multiple languages,
the first line is rotate and the second lists the locale names separated
by spaces. Each locale's counts.txt lists the number of images for each
minute, starting at 00:00. Numbered images are additional quotes for that
minute. The plugin selects one consistently for the minute and varies the
selection by date. Older packs without counts.txt use the unnumbered image.

The Kindle must already have KOReader installed and working.
See the Kindle guide for installation and sleep settings.

Multiple independent clocks
---------------------------
Install literatureclock.koplugin once in KOReader. Update it when a new
plugin version is available.

On the Kindle, put each generated LiteratureClock folder's contents in
a separate directory under /mnt/us/LiteratureClock/clocks/:

LiteratureClock/
  clocks/
    espanol/
      player.conf
      es-ES/
        0000.png
        ...
    english/
      player.conf
      en-US/
        0000.png
        ...

The picker uses each directory name, replacing hyphens and underscores
with spaces. Keep each collection's player.conf and locale folders
together. Open KOReader → Literature Clock and select a clock. A legacy
player.conf directly in LiteratureClock is still supported as the default clock.

Text packages contain manifest.json and one JSON file per locale.
The same plugin detects both formats. Keep awake is enabled by default
while the clock runs on supported devices and can be toggled in the clock controls.

To recover sleep after an unexpected KOReader exit on Kindle, open Keep alive and choose Close.
