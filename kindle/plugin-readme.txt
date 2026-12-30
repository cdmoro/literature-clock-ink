Literature Clock Ink · KOReader plugin

1. Copy literatureclock.koplugin to koreader/plugins/ on the Kindle.
2. Put the image collection in LiteratureClock/ at the Kindle storage root.
3. Restart KOReader and select Literature Clock.

If you downloaded a basic image package, it already includes the plugin.
For images generated elsewhere, arrange them like this:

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
