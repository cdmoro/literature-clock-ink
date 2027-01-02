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

## KOReader 用テキスト時計

テキスト時計をデザインして KOReader 用にダウンロードできます。Python は不要です。

[KOReader 用テキスト時計](/en/guide/text-clock)

## Kindle でのインストール例

この例は Kindle でテストしました。プラグインは /mnt/us/LiteratureClock を使用します。Kobo と PocketBook ではパスとスリープ動作の調整と検証が必要です。

[Kindle](/ja-JP/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>CLI の詳細</summary>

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


</details>
