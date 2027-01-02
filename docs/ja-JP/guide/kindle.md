# Kindle

## KOReader 用テキスト時計

テキスト時計をデザインして KOReader 用にダウンロードできます。Python は不要です。

[KOReader 用テキスト時計](/en/guide/text-clock)

<details>
<summary>CLI の詳細 · Kindle</summary>

## 準備

動作する KOReader を入れた Kindle、データ通信用 USB ケーブル、コンピューターが必要です。充電してファイルをバックアップしてください。

## 手順 1 · 画像を用意する

[CLI の詳細](/ja-JP/guide/cli) · [時計をダウンロード](/ja-JP/guide/releases)

::: info
プラグインが最新版なら、更新時だけ再コピーしてください。 時計の追加や変更には、その画像と設定をコピーします。
:::

## 手順 2 · Kindle にコピー

Kindle を USB で接続します。展開した ZIP のフォルダー、または生成先フォルダーを開きます。コピーする2つのフォルダーが入っています。

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    ja-JP/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

literatureclock.koplugin を Kindle の koreader/plugins/ にコピーします。

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

## 手順 3 · KOReader を開く

Kindle を安全に取り出します。Kindle のホームから KOReader を開きます。KUAL を使う場合はそこで KOReader を選びます。コピー時に開いていた場合は終了して開き直し、プラグインを読み込ませます。

## 手順 4 · Literature Clock を開く

KOReader のメニューで Literature Clock をタップします。Kindle の現在時刻に合う画像が表示されます。画面をタップして一時停止、再開、終了できます。

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="以前の名前が表示された KOReader メニュー。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>以前の名前が表示された KOReader メニュー。</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Literature Clock を表示する Kindle Paperwhite 1。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Literature Clock を表示する Kindle Paperwhite 1。</figcaption>
</figure>

完了です。コンピューターを接続せずに動作します。数分待って時刻が進むことを確認します。

<details>
<summary>確認とトラブル対応</summary>

Kindle のルートに LiteratureClock/player.conf と画像があり、KOReader の plugins にプラグインがあるか確認します。KOReader を再起動します。時刻が違う場合は Kindle 設定の端末時刻を確認します。画像が止まったらスリープを確認します。

</details>

[参考チュートリアル · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)

</details>
