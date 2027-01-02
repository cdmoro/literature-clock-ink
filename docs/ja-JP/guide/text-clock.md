# KOReader 用テキスト時計

KOReader 用のテキスト時計をデザインしてダウンロードできます。Python は不要です。

[時計デザイナー](/ja-JP/design-your-clock)で「Text for KOReader」を選び、時計を設定してダウンロードします。時計、プラグイン、またはインストール手順付きの両方をダウンロードできます。まとめた ZIP には `LiteratureClock/` と `koreader/plugins/` が含まれます。

テキスト時計は引用文を JSON ファイルに保存し、KOReader が表示します。複数の言語を使うと、KOReader は毎分ランダムに言語を選びます。時計の操作画面で言語を固定することもできます。言語は 1 つでも複数でも設定できます。

## インストール

`LiteratureClock/` を Kindle のストレージに、`literatureclock.koplugin/` を `koreader/plugins/` にコピーします。KOReader を再起動して Literature Clock を開きます。既存の時計を残すには、新しいカタログを `LiteratureClock/name/` に置きます。

選択した時計を KOReader のスリープ画面に表示するには、KOReader のメインメニューで **Clock on sleep screen** を有効にします。端末がスリープに入るとプラグインが時計を描画し、次に起動して再びスリープするまで画像は固定されます。最初はインストール済みの先頭の時計が使われ、別の時計を開くとそれが選択状態になります。

公開されているテキスト時計のパッケージには `LiteratureClock/` が含まれます。KOReader プラグインも別途ダウンロードしてください。
