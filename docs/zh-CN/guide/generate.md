# 生成图片

## 使用基础设计生成

要使用默认设计生成图片，请在项目文件夹中运行此命令。它会在 images/ 中为指定语言每分钟生成一张图片。

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales zh-CN
```

## 高级 CLI 选项

本进阶指南介绍如何通过终端生成图片时钟。日常使用时，请在网页上设计并下载文字时钟。

[CLI](/zh-CN/guide/cli)

<a id="interactive-preview"></a>

## 本地交互式预览

除了 `generate` 的快速样图，`python3 clock.py preview` 还会打开本地交互式预览，供你调整设置并查看实际 PNG。

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
