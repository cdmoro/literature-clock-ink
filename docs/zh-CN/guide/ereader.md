# E-reader

在电子阅读器上安装 Literature Clock 时，时钟使用 KOReader 插件。需要已安装且能正常运行 KOReader 的设备，例如 Kindle、Kobo 或 PocketBook。

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## KOReader 文字时钟

设计并下载适用于 KOReader 的文字时钟，无需 Python。

[KOReader 文字时钟](/en/guide/text-clock)

## Kindle 安装示例

此示例已在 Kindle 上测试。插件使用 /mnt/us/LiteratureClock。Kobo 和 PocketBook 上的路径和休眠行为仍需适配和验证。

[Kindle](/zh-CN/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>高级 CLI</summary>

## 安装多个时钟

一个插件即可在 KOReader 中选择不同的时钟。每个时钟都有自己的图片和配置。

1. 为每个时钟指定不同的 --clock-name。可以使用同一个输出文件夹。

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. 将 LiteratureClock 复制到 Kindle 并与现有文件夹合并。时钟已放在 LiteratureClock/clocks 中。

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

3. KOReader 将文件夹名中的连字符和下划线替换为空格。例如 english_dark 显示为 english dark。

4. 打开 KOReader → Literature Clock 并选择时钟。LiteratureClock 下直接存在的有效 player.conf 也会作为默认时钟显示。


</details>
