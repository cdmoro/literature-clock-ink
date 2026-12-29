# Kindle

## 开始之前

需要已安装且可用 KOReader 的 Kindle、USB 数据线和含项目的电脑。请充电并备份个人文件。

## 步骤 1 · 选择图片

[入门](/zh-CN/guide/start)

按入门指南准备 Python 和依赖项。选择型号配置。对于 Paperwhite 2 或 3，将 paperwhite-1 改为 paperwhite-2 或 paperwhite-3。完整生成会为每种语言创建 1,440 张图片。检查剩余空间。

常见分辨率

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[设计时钟](/zh-CN/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales zh-CN
```

[Python 预览](/zh-CN/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales zh-CN --out LiteraryClock
```

## 步骤 2 · 复制到 Kindle

用 USB 连接 Kindle 并打开存储。

将 LiteraryClock 复制到 Kindle 根目录。文件应位于 /mnt/us/LiteraryClock/player.conf。

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    zh-CN/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## KOReader 触控操作

将 literaryclock.koplugin 直接复制到 KOReader 的 plugins 目录。弹出 Kindle 并重启 KOReader。在菜单中选择 Literature Clock。轻触屏幕可暂停、继续或退出。KUAL 可以打开 KOReader。

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="显示旧名称的 KOReader 菜单。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>显示旧名称的 KOReader 菜单。</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## 日常使用

从 KOReader 菜单打开 Literature Clock。插件根据 Kindle 时间选择图片，并在运行时每分钟更新。轻触屏幕可暂停、继续或退出。电脑可以断开。休眠可能中断更新。稍后检查分钟是否变化。

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="显示 Literature Clock 的 Kindle Paperwhite 1。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>显示 Literature Clock 的 Kindle Paperwhite 1。</figcaption>
</figure>

## 让 Kindle 保持唤醒

在 KOReader 中打开工具 (🔧) → 更多工具 → Keep alive。点击 Stay alive，使 Kindle 在关闭提示后保持唤醒。然后打开 Literature Clock。要恢复正常休眠，打开 Keep alive 并选择 Close。这会消耗更多电量。如果 KOReader 意外退出，请打开 Keep alive 并点击 Close。检查不触摸屏幕时时间是否继续前进。

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="在工具选项卡中打开 More tools。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>在工具选项卡中打开 More tools。</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="工具菜单中已启用 Keep alive。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>工具菜单中已启用 Keep alive。</figcaption>
</figure>

## 自定义语言

使用 rotate 生成另一组图片以轮换语言。在 Kindle 上保留 LiteraryClock 名称。

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## 检查与排障

检查 Kindle 根目录中的 LiteraryClock/player.conf 和图片，以及 KOReader plugins 中的插件。重启 KOReader。时间错误时检查 Kindle 设置中的设备时间。图片冻结时检查是否休眠。

[参考教程 · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
