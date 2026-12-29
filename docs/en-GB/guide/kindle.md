# Kindle

## Before you begin

You need a Kindle with KOReader installed and working, a USB data cable and a computer with the project. Charge the Kindle and back up personal files.

## Step 1 · Choose images

[Getting started](/en-GB/guide/start)

On your computer, follow Getting started to prepare Python and dependencies. Select your model’s profile. For Paperwhite 2 or 3, replace paperwhite-1 with paperwhite-2 or paperwhite-3. Full generation creates 1,440 images per language. Check free space before copying.

Common resolutions

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Design your clock](/en-GB/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales en-GB
```

[Python preview](/en-GB/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales en-GB --out LiteraryClock
```

## Step 2 · Copy to Kindle

Connect the Kindle by USB and open its storage.

Copy LiteraryClock to the Kindle root. The file should be at /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    en-GB/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Touch controls with KOReader

Copy literaryclock.koplugin directly into the KOReader plugins folder. Eject the Kindle and restart KOReader. Find Literature Clock in its menu. Tap the screen to pause, resume or exit. KUAL can open KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader menu. The screenshot shows the former name." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader menu. The screenshot shows the former name.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Daily use

Open Literature Clock from the KOReader menu. The plugin chooses an image using the Kindle clock and updates it every minute while active. Tap to pause, resume or exit. The computer can stay disconnected. Sleep may interrupt updates. Check that the minute changes after a while.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 displaying Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 displaying Literature Clock.</figcaption>
</figure>

## Keeping the Kindle awake

In KOReader open Tools (🔧) → More tools → Keep alive. In the dialogue, tap Stay alive to keep the Kindle awake after the dialogue closes. Then open Literature Clock. To restore normal sleep, open Keep alive and choose Close. This uses more battery. If KOReader terminates unexpectedly, open Keep alive and tap Close to restore normal behaviour. Check that the time advances without touching the screen.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Open More tools in the Tools tab." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Open More tools in the Tools tab.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive enabled in the Tools menu." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive enabled in the Tools menu.</figcaption>
</figure>

## Customise languages

Generate another collection with rotate to alternate languages. Keep the name LiteraryClock on the Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Check and troubleshoot

Check LiteraryClock/player.conf and the images in the Kindle root and the plugin in KOReader plugins. Restart KOReader. If the time is wrong, check Device Time in Kindle settings. If the image freezes, check whether the Kindle went to sleep.

[Reference tutorial · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
