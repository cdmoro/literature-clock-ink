# E-reader

電子書籍リーダーに Literature Clock をインストールするには、KOReader のプラグインを使います。Kindle、Kobo、PocketBook など、KOReader がインストールされ正常に動作する端末が必要です。

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Kindle でのインストール例

この例は Kindle でテストしました。プラグインは /mnt/us/LiteratureClock を使用します。Kobo と PocketBook ではパスとスリープ動作の調整と検証が必要です。

### 準備

動作する KOReader を入れた Kindle、データ通信用 USB ケーブル、コンピューターが必要です。充電してファイルをバックアップしてください。

### 手順 1 · 画像を用意する

時計をデザインして自分の画像集を作るか、画像をダウンロードして基本パッケージを使います。LiteratureClock と literatureclock.koplugin のフォルダーが揃ったら手順2へ進みます。

- [時計をデザイン](/ja-JP/design-your-clock)
- [画像をダウンロード](/ja-JP/guide/releases)

::: info
プラグインが最新版なら、更新時だけ再コピーしてください。 時計の追加や変更には、その画像と設定をコピーします。
:::

### 手順 2 · Kindle にコピー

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

### 手順 3 · KOReader を開く

Kindle を安全に取り出します。Kindle のホームから KOReader を開きます。KUAL を使う場合はそこで KOReader を選びます。コピー時に開いていた場合は終了して開き直し、プラグインを読み込ませます。

### 手順 4 · Kindle をスリープさせない

KOReader で ツール (🔧) → その他のツール → Keep alive を開きます。Stay alive を押すと通知を閉じた後も Kindle が起動状態を保ちます。通常のスリープに戻すには Keep alive を開き Close を選びます。電池を多く消費します。KOReader が予期せず終了した場合は Keep alive を開いて Close を押してください。画面に触れず時刻が進むか確認します。

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="ツールタブで More tools を開きます。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>ツールタブで More tools を開きます。</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="ツールメニューで Keep alive が有効です。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>ツールメニューで Keep alive が有効です。</figcaption>
</figure>

### 手順 5 · Literature Clock を開く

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


<a id="install-multiple-clocks"></a>

## 複数の時計をインストール

一つのプラグインで KOReader から時計を選べます。時計ごとに画像と設定を持ちます。

1. 時計ごとに異なる --clock-name を指定して生成します。出力先は共通で構いません。

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. LiteratureClock を Kindle にコピーし、既存のフォルダーと統合します。時計はすでに LiteratureClock/clocks に配置されています。

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. KOReader はフォルダー名のハイフンとアンダースコアを空白に置き換えます。english_dark は english dark と表示されます。

4. KOReader → Literature Clock を開いて時計を選びます。LiteratureClock 直下の有効な player.conf も既定の時計として表示されます。

