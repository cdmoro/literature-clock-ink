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

## Kindle 安装示例

此示例已在 Kindle 上测试。插件使用 /mnt/us/LiteratureClock。Kobo 和 PocketBook 上的路径和休眠行为仍需适配和验证。

### 开始之前

需要装有可用 KOReader 的 Kindle、USB 数据线和电脑。请为 Kindle 充电并备份文件。

### 步骤 1 · 获取图片

选择设计时钟创建自己的合集，或下载图片使用基础包。准备好 LiteratureClock 和 literatureclock.koplugin 文件夹后，继续步骤 2。

- [设计时钟](/zh-CN/design-your-clock)
- [下载图片](/zh-CN/guide/releases)

::: info
插件已是最新版本时无需重复复制，更新时再复制。 安装或更改时钟时，复制其图片和配置即可。
:::

### 步骤 2 · 复制到 Kindle

通过 USB 连接 Kindle。打开解压后的 ZIP 文件夹或生成输出文件夹，其中有要复制的两个文件夹。

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    zh-CN/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

将 literatureclock.koplugin 复制到 Kindle 的 koreader/plugins/。

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### 步骤 3 · 打开 KOReader

安全弹出 Kindle。通过 Kindle 主页打开 KOReader。如果使用 KUAL，可在其中选择 KOReader。若复制时已打开，请退出并重新打开以识别插件。

### 步骤 4 · 让 Kindle 保持唤醒

在 KOReader 中打开工具 (🔧) → 更多工具 → Keep alive。点击 Stay alive，使 Kindle 在关闭提示后保持唤醒。要恢复正常休眠，打开 Keep alive 并选择 Close。这会消耗更多电量。如果 KOReader 意外退出，请打开 Keep alive 并点击 Close。检查不触摸屏幕时时间是否继续前进。

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="在工具选项卡中打开 More tools。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>在工具选项卡中打开 More tools。</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="工具菜单中已启用 Keep alive。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>工具菜单中已启用 Keep alive。</figcaption>
</figure>

### 步骤 5 · 打开 Literature Clock

在 KOReader 菜单中轻触 Literature Clock。时钟显示 Kindle 当前时间对应的图片。轻触屏幕可暂停、继续或退出。

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="显示旧名称的 KOReader 菜单。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>显示旧名称的 KOReader 菜单。</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="显示 Literature Clock 的 Kindle Paperwhite 1。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>显示 Literature Clock 的 Kindle Paperwhite 1。</figcaption>
</figure>

完成。时钟无需连接电脑即可运行。等待几分钟并检查时间是否变化。

<details>
<summary>检查与排障</summary>

检查 Kindle 根目录中的 LiteratureClock/player.conf 和图片，以及 KOReader plugins 中的插件。重启 KOReader。时间错误时检查 Kindle 设置中的设备时间。图片冻结时检查是否休眠。

</details>

[参考教程 · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

