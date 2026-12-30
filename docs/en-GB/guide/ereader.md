# E-reader

To install Literature Clock on an e-reader, the clock uses a KOReader plugin. You need a device with KOReader installed and working, such as a Kindle, Kobo or PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Kindle installation example

This example was tested on a Kindle. The current plugin uses /mnt/us/LiteratureClock. The path and sleep behaviour still need adaptation and validation on Kobo and PocketBook.

### Before you begin

You need a Kindle with KOReader installed and working, a USB data cable and a computer. Charge the Kindle and back up your personal files.

### Step 1 · Get the images

Choose Design your clock to create a collection or Download images to use a basic package. Once you have the LiteratureClock and literatureclock.koplugin folders, continue to step 2.

- [Design your clock](/en-GB/design-your-clock)
- [Download images](/en-GB/guide/releases)

::: info
If the plugin is already installed and up to date, there is no need to copy it again. Copy it when it is updated. To install or change a clock, copy its images and configuration.
:::

### Step 2 · Copy to Kindle

Connect the Kindle via USB. Open the extracted ZIP folder or the generated output folder. Both folders to copy are there.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    en-GB/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Copy literatureclock.koplugin to koreader/plugins/ on the Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Step 3 · Open KOReader

Eject the Kindle from the computer. Open KOReader from the Kindle home screen. If you use KUAL, select KOReader there. If it was already open when you copied the plugin, exit and reopen it so it detects the plugin.

### Step 4 · Keeping the Kindle awake

In KOReader open Tools (🔧) → More tools → Keep alive. In the dialogue, tap Stay alive to keep the Kindle awake after the dialogue closes. To restore normal sleep, open Keep alive and choose Close. This uses more battery. If KOReader terminates unexpectedly, open Keep alive and tap Close to restore normal behaviour. Check that the time advances without touching the screen.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Open More tools in the Tools tab." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Open More tools in the Tools tab.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive enabled in the Tools menu." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive enabled in the Tools menu.</figcaption>
</figure>

### Step 5 · Open Literature Clock

In the KOReader menu, tap Literature Clock. The clock displays the image for the Kindle’s current time. Tap the screen to pause, resume or exit.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader menu. The screenshot shows the former name." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader menu. The screenshot shows the former name.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 displaying Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 displaying Literature Clock.</figcaption>
</figure>

Done. The clock runs with the computer disconnected. Leave it for a few minutes and check that the time advances.

<details>
<summary>Check and troubleshoot</summary>

Check LiteratureClock/player.conf and the images in the Kindle root and the plugin in KOReader plugins. Restart KOReader. If the time is wrong, check Device Time in Kindle settings. If the image freezes, check whether the Kindle went to sleep.

</details>

[Reference tutorial · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

## Install multiple clocks

One plugin lets you choose different clocks in KOReader. Each clock has its own folder, images and configuration.

1. Generate each clock with a different --clock-name. You can use the same output folder for all of them.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copy LiteratureClock to the Kindle and merge its contents with the existing folder. Generation already places each clock in LiteratureClock/clocks.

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

3. KOReader shows the folder name with hyphens and underscores replaced by spaces. For example, english_dark appears as english dark.

4. Open KOReader → Literature Clock and choose a clock. An existing valid player.conf directly in LiteratureClock also appears as the default clock.

