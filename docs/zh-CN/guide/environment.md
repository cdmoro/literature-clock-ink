# 准备环境

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

安装 Python 3.9 或更新版本。创建虚拟环境并用 pip 安装依赖。在 Windows 上用 `python` 代替 `python3`。

在包含 clock.py 的项目文件夹中打开终端。

Windows · PowerShell

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
```

macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

[生成图片](/zh-CN/guide/generate)
