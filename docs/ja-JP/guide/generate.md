# 画像を生成

## 基本デザインで生成

既定のデザインで画像を生成するには、プロジェクトフォルダーで次のコマンドを実行します。指定言語の画像が毎分1枚、images/ 内に生成されます。

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ja-JP
```

## 任意 · デザインを変更

[時計をデザイン](/ja-JP/design-your-clock)

ショーケースでデザインを選び、コマンドをコピーします。言語ごとに毎分の画像を生成します。

<a id="interactive-preview"></a>

## ローカルの対話型プレビュー

`generate` の簡易サンプルに加えて、`python3 clock.py preview` は設定を試して実際の PNG を確認できるローカルの対話型プレビューを開きます。

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
