# 環境を準備

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

Python 3.9 以降をインストールし、仮想環境を作成して pip で依存関係を入れます。Windows では `python3` の代わりに `python` を使います。

clock.py があるプロジェクトフォルダーでターミナルを開きます。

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

[画像を生成](/ja-JP/guide/generate)
