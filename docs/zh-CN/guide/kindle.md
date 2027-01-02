# Kindle

## KOReader 文字时钟

设计并下载适用于 KOReader 的文字时钟，无需 Python。

[KOReader 文字时钟](/en/guide/text-clock)

<details>
<summary>高级 CLI · Kindle</summary>

## 开始之前

需要装有可用 KOReader 的 Kindle、USB 数据线和电脑。请为 Kindle 充电并备份文件。

## 步骤 1 · 获取图片

[高级 CLI](/zh-CN/guide/cli) · [下载时钟](/zh-CN/guide/releases)

::: info
插件已是最新版本时无需重复复制，更新时再复制。 安装或更改时钟时，复制其图片和配置即可。
:::

## 步骤 2 · 复制到 Kindle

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

## 步骤 3 · 打开 KOReader

安全弹出 Kindle。通过 Kindle 主页打开 KOReader。如果使用 KUAL，可在其中选择 KOReader。若复制时已打开，请退出并重新打开以识别插件。

## 步骤 4 · 打开 Literature Clock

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

</details>
