# KOReader 文字时钟

设计并下载适用于 KOReader 的文字时钟，无需 Python。

在[时钟设计器](/zh-CN/design-your-clock)中选择“Text for KOReader”，配置时钟并下载。可以单独下载时钟、插件，或下载包含安装说明的组合包。组合 ZIP 包含 `LiteratureClock/` 和 `koreader/plugins/`。

文字时钟将引文保存在 JSON 文件中，由 KOReader 显示。选择多个语言时，KOReader 每分钟随机选择一种；也可以在时钟控制项中固定语言。可以使用一种或多种语言。

## 安装

将 `LiteratureClock/` 复制到 Kindle 存储空间，并将 `literatureclock.koplugin/` 复制到 `koreader/plugins/`。重启 KOReader 并打开 Literature Clock。若要保留已有时钟，请将新目录放入 `LiteratureClock/name/`。

要在 KOReader 休眠屏幕上显示选定的时钟，请在 KOReader 主菜单中启用 **Clock on sleep screen**。设备进入休眠时，插件会绘制时钟；画面会保持静止，直到设备下次唤醒并再次休眠。默认使用第一个已安装的时钟；打开其他时钟后，它就会成为当前选定的时钟。

已发布的文字时钟包包含 `LiteratureClock/`。还需要单独下载 KOReader 插件。
