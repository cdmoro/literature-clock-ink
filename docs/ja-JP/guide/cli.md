# コマンドラインオプション

このページでは clock.py のオプションを説明します。ターミナルではオプション名と値をそのまま入力してください。

```sh
python3 clock.py generate --locales ja-JP
```

## 画面とレイアウト

`--device` は端末プロファイルを選択します（`devices` で一覧表示）。`--layout vertical|horizontal` は向き、`--width` と `--height` は任意の寸法を指定します。`--body-align auto|left|center|right` は引用文の配置、`--font-weight regular|bold` は太さを指定します。`--header` は見出しの内容、`--header-text` は `{{time}}`、`{{locale}}`、`{{language}}` を使う任意の文字列、`--header-align` は配置を指定します。`--attribution` と `--attribution-align` は作品名と著者の表示を設定します。

## フォント

`--font serif|sans|monospace`、Google Fonts のファミリー名を指定する `--google-font`、またはローカルの TTF/OTF ファイルを指定する `--local-font` を使います。カスタムフォントの2つの指定方法は併用できません。Google Fonts の初回取得にはインターネット接続が必要です。

## 背景、枠、色

`--background-style` は組み込み背景（`plain`、`paper`、`lines`、`dots`、`botanical`、`waves`、`landscape`）を選択します。`--background-photo` はローカルの PNG、JPEG、WebP 画像（最大10 MB、25メガピクセル）を使います。`--border` は枠を選びます。`--theme light|dark` と `--display mono|color` は配色を設定し、`--text-color`、`--highlight-color`、`--background-color` で色を指定できます。

## 言語と生成

`--locales` は言語コードを1つ以上、または `all` を受け取ります。`--mode single|fixed|rotate` は固定言語またはローテーションを選びます。`--out` は出力フォルダー、`--clock-name` は時計名を指定します。`--overwrite` は既存画像を置き換え、`--no-review` はサンプル確認を省略します。`--include-unsafe` と `--config` はサブコマンドより前に指定します。

`--locales` を省略し、プロジェクトファイルが自動選択の場合、対応していればシステムのロケールを使用し、そうでなければイギリス英語（`en-GB`）を使用します。

`--footer-style` は旧デザインとの互換性のための古いオプションです。

## その他のコマンド

`sample` は画像を1枚作成し、`preview` は操作できるプレビューを開きます（`--port` でポートを変更）。`export` はカタログを書き出し、`frame` は画像パスを表示します。`devices` と `languages` は一覧を表示し、`validate` は設定を表示します。

サブコマンドのオプション：`sample` は `--out` と `--time`、`preview` は `--port`、`export` は `--out` を受け取ります。`frame` には `--time` が必須で、`--dir` も指定できます。

```sh
python3 clock.py generate --locales ja-JP
```
