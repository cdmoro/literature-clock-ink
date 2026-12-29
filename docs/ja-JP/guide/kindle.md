# Kindle

## 準備

KOReader がインストールされ動作する Kindle、USB データケーブル、プロジェクトのあるコンピューターが必要です。充電して個人ファイルをバックアップします。

## 手順 1 · 画像を選ぶ

[はじめに](/ja-JP/guide/start)

開始手順に従い Python と依存関係を準備します。モデルのプロファイルを選びます。Paperwhite 2 または 3 では paperwhite-1 を paperwhite-2 または paperwhite-3 に変更します。全生成では言語ごとに 1,440 枚の画像が作られます。空き容量を確認してください。

主な解像度

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[時計をデザイン](/ja-JP/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales ja-JP
```

[Python プレビュー](/ja-JP/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales ja-JP --out LiteraryClock
```

## 手順 2 · Kindle にコピー

USB で Kindle に接続し、ストレージを開きます。

LiteraryClock を Kindle のルートにコピーします。/mnt/us/LiteraryClock/player.conf にファイルがあることを確認します。

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    ja-JP/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## KOReader のタッチ操作

literaryclock.koplugin を KOReader の plugins フォルダーに直接コピーします。Kindle を取り出し KOReader を再起動します。メニューから Literature Clock を選びます。画面をタップして一時停止、再開、終了できます。KUAL から KOReader を開けます。

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="以前の名前が表示された KOReader メニュー。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>以前の名前が表示された KOReader メニュー。</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## 日常の操作

KOReader のメニューから Literature Clock を開きます。プラグインは Kindle の時刻で画像を選び、動作中は毎分更新します。画面をタップして一時停止、再開、終了できます。コンピューターは切断できます。スリープで更新が中断する場合があります。分が変わるか確認してください。

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Literature Clock を表示する Kindle Paperwhite 1。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Literature Clock を表示する Kindle Paperwhite 1。</figcaption>
</figure>

## Kindle をスリープさせない

KOReader で ツール (🔧) → その他のツール → Keep alive を開きます。Stay alive を押すと通知を閉じた後も Kindle が起動状態を保ちます。その後 Literature Clock を開きます。通常のスリープに戻すには Keep alive を開き Close を選びます。電池を多く消費します。KOReader が予期せず終了した場合は Keep alive を開いて Close を押してください。画面に触れず時刻が進むか確認します。

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="ツールタブで More tools を開きます。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>ツールタブで More tools を開きます。</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="ツールメニューで Keep alive が有効です。" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>ツールメニューで Keep alive が有効です。</figcaption>
</figure>

## 言語を設定する

rotate で別のコレクションを生成すると言語を切り替えられます。Kindle では LiteraryClock という名前を使ってください。

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## 確認とトラブル対応

Kindle のルートに LiteraryClock/player.conf と画像があり、KOReader の plugins にプラグインがあるか確認します。KOReader を再起動します。時刻が違う場合は Kindle 設定の端末時刻を確認します。画像が止まったらスリープを確認します。

[参考チュートリアル · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
