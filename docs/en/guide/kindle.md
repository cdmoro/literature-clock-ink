# Kindle

## Text clock for KOReader

Design and download a text clock for KOReader. No Python is needed.

[Text clock for KOReader](/en/guide/text-clock)

<details>
<summary>Advanced CLI · Kindle</summary>

## Before you begin

You need a Kindle with KOReader installed and working, a USB data cable and a computer. Charge the Kindle and back up your personal files.

## Step 1 · Get the images

[Advanced CLI](/en/guide/cli) · [Download clocks](/en/guide/releases)

::: info
If the plugin is already installed and up to date, there is no need to copy it again. Copy it when it is updated. To install or change a clock, copy its images and configuration.
:::

## Step 2 · Copy to Kindle

Connect the Kindle via USB. Open the extracted ZIP folder or the generated output folder. You will find both folders to copy there.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    en-US/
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

## Step 3 · Open KOReader

Eject the Kindle from the computer. Open KOReader from the Kindle home screen. If you use KUAL, select KOReader there. If it was already open when you copied the plugin, exit and reopen it so it detects the plugin.

## Step 4 · Open Literature Clock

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

</details>
