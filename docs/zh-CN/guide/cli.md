# 命令行选项

本页介绍 clock.py 的选项。在终端中请保持选项名称和值不变。

```sh
python3 clock.py generate --locales zh-CN
```

## 屏幕与布局

`--device` 选择设备配置（运行 `devices` 查看列表）。`--layout vertical|horizontal` 设置方向；`--width` 和 `--height` 设置自定义尺寸。`--body-align auto|left|center|right` 设置引文对齐方式，`--font-weight regular|bold` 设置字重。`--header` 选择页眉内容；`--header-text` 设置自定义文本，可使用 `{{time}}`、`{{locale}}`、`{{language}}`；`--header-align` 设置对齐方式。`--attribution` 和 `--attribution-align` 控制书名与作者的显示。

## 字体

使用 `--font serif|sans|monospace`，或用 `--google-font` 指定 Google Fonts 字体系列名称，也可用 `--local-font` 指定本地 TTF/OTF 文件路径。两个自定义字体选项不能同时使用。首次下载 Google Fonts 需要联网。

## 背景、边框与颜色

`--background-style` 选择内置背景（`plain`、`paper`、`lines`、`dots`、`botanical`、`waves`、`landscape`）。`--background-photo` 使用本地 PNG、JPEG 或 WebP 图片（最大 10 MB、2500 万像素）。`--border` 选择边框。`--theme light|dark` 和 `--display mono|color` 设置配色；`--text-color`、`--highlight-color`、`--background-color` 设置自定义颜色。

## 语言与生成

`--locales` 接受一个或多个语言代码，也可用 `all`；`--mode single|fixed|rotate` 选择固定语言或轮换。`--out` 设置输出文件夹，`--clock-name` 设置时钟名称。`--overwrite` 替换现有图片。`--no-review` 跳过样图检查。`--include-unsafe` 和 `--config` 要放在子命令之前。

如果省略 `--locales` 且项目文件使用自动选择，系统语言受支持时将使用该语言；否则使用英式英语（`en-GB`）。

`--footer-style` 是用于兼容旧设计的旧版选项。

## 其他命令

`sample` 生成一张图片；`preview` 打开交互式预览（`--port` 可更改端口）。`export` 导出引文目录，`frame` 输出图片路径，`devices` 和 `languages` 列出配置，`validate` 显示设置。

子命令选项：`sample` 接受 `--out` 和 `--time`；`preview` 接受 `--port`；`export` 接受 `--out`；`frame` 必须指定 `--time`，也可指定 `--dir`。

```sh
python3 clock.py generate --locales zh-CN
```
