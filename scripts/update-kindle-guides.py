"""Write the user-facing Kindle guide in each documentation language."""
import json
import html
from pathlib import Path

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text())
notes = json.loads((root / "scripts/kindle-guide-notes.json").read_text(encoding="utf-8"))
acquire = json.loads((root / "scripts/kindle-acquire.json").read_text(encoding="utf-8"))
copy_notes = json.loads((root / "scripts/kindle-copy-notes.json").read_text(encoding="utf-8"))
requirements_by_language = json.loads((root / "scripts/kindle-requirements.json").read_text(encoding="utf-8"))
intros = json.loads((root / "scripts/home-intros.json").read_text(encoding="utf-8"))
groups = json.loads((root / "scripts/navigation-groups.json").read_text(encoding="utf-8"))
assert set(acquire) == set(languages)
assert set(copy_notes) == set(languages)
assert set(requirements_by_language) == set(languages)
assert set(notes) == set(languages)
# Prepare, transfer, run, limitations, stop
steps = {
"es-ES": ("Preparar imágenes","Copiá la carpeta completa generada al almacenamiento USB del Kindle y renombrala LiteratureClock. Debe contener play.sh, player.conf y las carpetas de idiomas. Expulsá la unidad.", "Desde una terminal disponible en el Kindle, abrí la carpeta y probá una imagen. Después iniciá el reloj.", "El reproductor usa eips para dibujar los PNG. Necesitás acceso a una terminal en el dispositivo. La copia USB sola no lo inicia. Falta validar el resultado en un Paperwhite físico. La interfaz del Kindle o la suspensión pueden interrumpir la pantalla. No se configura el inicio automático.", "Para detenerlo, presioná Ctrl+C en la terminal."),
"en-US": ("Prepare images","Copy the entire generated folder to the Kindle USB storage and rename it LiteratureClock. It must contain play.sh, player.conf and the language folders. Eject the drive.", "From an available terminal on the Kindle, open the folder and test one image. Then start the clock.", "The player uses eips to draw PNGs. A terminal on the device is required. USB copying alone does not start it. Physical Paperwhite validation is pending. The Kindle interface or sleep may interrupt the display. Automatic startup is not configured.", "Press Ctrl+C in the terminal to stop it."),
"en-GB": ("Prepare images","Copy the entire generated folder to the Kindle USB storage and rename it LiteratureClock. It must contain play.sh, player.conf and the language folders. Eject the drive.", "From an available terminal on the Kindle, open the folder and test one image. Then start the clock.", "The player uses eips to draw PNGs. A terminal on the device is required. USB copying alone does not start it. Physical Paperwhite validation is pending. The Kindle interface or sleep may interrupt the display. Automatic startup is not configured.", "Press Ctrl+C in the terminal to stop it."),
"de-DE": ("Bilder vorbereiten","Kopiere den gesamten erzeugten Ordner auf den Kindle und nenne ihn LiteratureClock. Er muss play.sh, player.conf und die Sprachordner enthalten. Wirf das Laufwerk aus.", "Öffne den Ordner in einem verfügbaren Kindle-Terminal und teste ein Bild. Starte dann die Uhr.", "Der Player nutzt eips für PNGs und benötigt ein Terminal. USB allein startet ihn nicht. Ein echter Paperwhite wurde noch nicht getestet. Oberfläche und Ruhezustand können die Anzeige unterbrechen. Kein automatischer Start.", "Mit Ctrl+C im Terminal beenden."),
"el-GR": ("Προετοιμασία εικόνων","Αντέγραψε ολόκληρο τον φάκελο στο Kindle ως LiteratureClock. Χρειάζονται play.sh, player.conf και οι φάκελοι γλωσσών. Κάνε εξαγωγή της μονάδας.", "Σε διαθέσιμο τερματικό του Kindle άνοιξε τον φάκελο και δοκίμασε μία εικόνα. Έπειτα ξεκίνησε το ρολόι.", "Χρειάζεται τερματικό και eips. Η αντιγραφή USB δεν ξεκινά το ρολόι. Δεν έχει δοκιμαστεί σε πραγματικό Paperwhite. Η αναστολή μπορεί να διακόψει την εικόνα. Δεν υπάρχει αυτόματη εκκίνηση.", "Σταμάτησε με Ctrl+C."),
"fr-FR": ("Préparer les images","Copiez tout le dossier généré sur le Kindle et nommez-le LiteratureClock. Il doit contenir play.sh, player.conf et les dossiers de langues. Éjectez le volume.", "Dans un terminal disponible sur le Kindle, ouvrez le dossier et testez une image. Lancez ensuite l’horloge.", "Le lecteur utilise eips et nécessite un terminal. La copie USB ne le démarre pas. Aucun Paperwhite physique n’a encore été testé. L’interface ou la veille peuvent interrompre l’affichage. Le démarrage automatique n’est pas configuré.", "Arrêtez avec Ctrl+C."),
"it-IT": ("Preparare le immagini","Copia l’intera cartella sul Kindle e rinominala LiteratureClock. Deve contenere play.sh, player.conf e le cartelle delle lingue. Espelli l’unità.", "Da un terminale disponibile sul Kindle apri la cartella e prova un’immagine. Poi avvia l’orologio.", "Il lettore usa eips e richiede un terminale. La copia USB non lo avvia. Il Paperwhite fisico resta da provare. Interfaccia e sospensione possono interrompere la visualizzazione. Avvio automatico non configurato.", "Termina con Ctrl+C."),
"pt-BR": ("Preparar imagens","Copie a pasta inteira para o Kindle e renomeie para LiteratureClock. Ela deve conter play.sh, player.conf e as pastas dos idiomas. Ejete a unidade.", "Em um terminal disponível no Kindle, abra a pasta e teste uma imagem. Depois inicie o relógio.", "O leitor usa eips e precisa de terminal. A cópia USB não inicia o relógio. Falta testar no Paperwhite físico. A interface ou suspensão podem interromper a imagem. O início automático não está configurado.", "Pare com Ctrl+C."),
"pt-PT": ("Preparar imagens","Copie a pasta completa para o Kindle e mude o nome para LiteratureClock. Deve conter play.sh, player.conf e as pastas dos idiomas. Ejete a unidade.", "Num terminal disponível no Kindle, abra a pasta e teste uma imagem. Depois inicie o relógio.", "O leitor usa eips e precisa de terminal. A cópia USB não inicia o relógio. Falta testar no Paperwhite físico. A interface ou suspensão podem interromper a imagem. O arranque automático não está configurado.", "Pare com Ctrl+C."),
"pl-PL": ("Przygotuj obrazy","Skopiuj cały folder na Kindle i nazwij go LiteratureClock. Musi zawierać play.sh, player.conf i foldery języków. Wysuń dysk.", "W dostępnym terminalu Kindle otwórz folder i sprawdź obraz. Następnie uruchom zegar.", "Odtwarzacz wymaga terminala i eips. Kopiowanie USB go nie uruchamia. Test na fizycznym Paperwhite jest potrzebny. Uśpienie lub interfejs mogą przerwać wyświetlanie. Brak automatycznego startu.", "Zatrzymaj przez Ctrl+C."),
"ru-RU": ("Подготовить изображения","Скопируйте всю папку на Kindle и назовите её LiteratureClock. В ней должны быть play.sh, player.conf и папки языков. Извлеките диск.", "В доступном терминале Kindle откройте папку и проверьте изображение. Затем запустите часы.", "Нужны терминал и eips. Копирование USB не запускает часы. Проверка на реальном Paperwhite ещё нужна. Сон или интерфейс могут прервать показ. Автозапуск не настроен.", "Остановите через Ctrl+C."),
"ar-AE": ("تحضير الصور","انسخ المجلد كاملاً إلى Kindle وسمّه LiteratureClock. يجب أن يحتوي على play.sh وplayer.conf ومجلدات اللغات. أخرج وحدة التخزين بأمان.", "افتح المجلد في طرفية متاحة على Kindle واختبر صورة، ثم شغّل الساعة.", "يتطلب المشغل طرفية و eips. النسخ عبر USB لا يشغله. لم يُختبر على Paperwhite فعلي بعد. قد يقطع السكون أو الواجهة العرض. التشغيل التلقائي غير مضبوط.", "أوقفه باستخدام Ctrl+C."),
"he-IL": ("הכנת תמונות","העתיקו את התיקייה כולה ל-Kindle ושנו את שמה ל-LiteratureClock. עליה להכיל play.sh, player.conf ותיקיות שפה. הוציאו את הכונן בבטחה.", "במסוף זמין ב-Kindle פתחו את התיקייה ובדקו תמונה. לאחר מכן הפעילו את השעון.", "נדרשים מסוף ו-eips. העתקה ב-USB אינה מפעילה את השעון. טרם נבדק ב-Paperwhite פיזי. שינה או הממשק עלולים להפסיק את התצוגה. אין הפעלה אוטומטית מוגדרת.", "עצרו באמצעות Ctrl+C."),
"ja-JP": ("画像を準備","生成フォルダー全体を Kindle にコピーし LiteratureClock に改名します。play.sh、player.conf、言語フォルダーが必要です。安全に取り出してください。", "Kindle で利用可能な端末からフォルダーを開き、画像をテストしてから時計を開始します。", "端末と eips が必要です。USB コピーだけでは開始しません。実機 Paperwhite は未検証です。スリープや画面操作で表示が中断する場合があります。自動起動は設定しません。", "Ctrl+C で停止します。"),
"ko-KR": ("이미지 준비","생성된 폴더 전체를 Kindle로 복사하고 LiteratureClock으로 바꾸세요. play.sh, player.conf 및 언어 폴더가 있어야 합니다. 드라이브를 안전하게 꺼내세요.", "Kindle에서 사용 가능한 터미널로 폴더를 열고 이미지를 시험한 후 시계를 시작하세요.", "터미널과 eips가 필요합니다. USB 복사만으로 시작되지 않습니다. 실제 Paperwhite 검증은 아직입니다. 절전이나 화면 인터페이스가 표시를 중단할 수 있습니다. 자동 시작은 설정하지 않습니다.", "Ctrl+C로 중지하세요."),
"zh-CN": ("准备图片","将整个生成的文件夹复制到 Kindle 并改名为 LiteratureClock。它应包含 play.sh、player.conf 和语言文件夹。安全弹出磁盘。", "在 Kindle 上可用的终端中打开文件夹，测试图片，然后启动时钟。", "需要终端和 eips。USB 复制不会启动时钟。尚未在实体 Paperwhite 上验证。休眠或界面可能中断显示。未配置自动启动。", "使用 Ctrl+C 停止。"),
"eo": ("Prepari bildojn","Kopiu la tutan dosierujon al Kindle kaj renomu ĝin LiteratureClock. Ĝi enhavu play.sh, player.conf kaj lingvajn dosierujojn. Sekure elĵetu la diskon.", "En disponebla Kindle-terminalo malfermu la dosierujon kaj provu bildon. Poste lanĉu la horloĝon.", "Necesas terminalo kaj eips. USB-kopio ne lanĉas ĝin. Fizika Paperwhite ankoraŭ ne estas provita. Dormo aŭ la interfaco povas interrompi la ekranon. Aŭtomata lanĉo ne estas agordita.", "Haltigu per Ctrl+C.")
}
assert set(steps) == set(languages)

# Step labels, notes about paths and the two playback modes.
labels = {
"es-ES": ("Paso","Elegir imágenes","Copiar al Kindle","Probar una imagen","Iniciar el reloj","El nombre de la carpeta es libre. Si elegís otro, usalo en la ruta del comando cd.","--once muestra una imagen y termina. El segundo comando mantiene el reloj funcionando.","Resoluciones habituales"),
"en-US": ("Step","Choose images","Copy to Kindle","Test one image","Start the clock","The folder name is your choice. If you use another name, change the path in the cd command.","--once displays one image and exits. The second command keeps the clock running.","Common resolutions"),
"en-GB": ("Step","Choose images","Copy to Kindle","Test one image","Start the clock","The folder name is your choice. If you use another name, change the path in the cd command.","--once displays one image and exits. The second command keeps the clock running.","Common resolutions"),
"de-DE": ("Schritt","Bilder wählen","Auf Kindle kopieren","Ein Bild testen","Uhr starten","Der Ordnername ist frei. Passe bei anderem Namen den cd-Pfad an.","--once zeigt ein Bild und endet. Der zweite Befehl lässt die Uhr laufen.","Häufige Auflösungen"),
"el-GR": ("Βήμα","Επιλογή εικόνων","Αντιγραφή στο Kindle","Δοκιμή εικόνας","Εκκίνηση ρολογιού","Το όνομα φακέλου είναι ελεύθερο. Άλλαξε τη διαδρομή του cd αν το αλλάξεις.","Το --once δείχνει μία εικόνα και τερματίζει. Η δεύτερη εντολή κρατά το ρολόι σε λειτουργία.","Συνήθεις αναλύσεις"),
"fr-FR": ("Étape","Choisir les images","Copier sur Kindle","Tester une image","Démarrer l’horloge","Le nom du dossier est libre. Adaptez le chemin de cd si vous le changez.","--once affiche une image puis termine. La seconde commande maintient l’horloge active.","Résolutions courantes"),
"it-IT": ("Passo","Scegli le immagini","Copia sul Kindle","Prova un’immagine","Avvia l’orologio","Il nome della cartella è libero. Se lo cambi, modifica il percorso di cd.","--once mostra un’immagine e termina. Il secondo comando mantiene attivo l’orologio.","Risoluzioni comuni"),
"pt-BR": ("Passo","Escolher imagens","Copiar para o Kindle","Testar uma imagem","Iniciar o relógio","O nome da pasta é livre. Se mudar, ajuste o caminho de cd.","--once mostra uma imagem e termina. O segundo comando mantém o relógio funcionando.","Resoluções comuns"),
"pt-PT": ("Passo","Escolher imagens","Copiar para o Kindle","Testar uma imagem","Iniciar o relógio","O nome da pasta é livre. Se mudar, ajuste o caminho de cd.","--once mostra uma imagem e termina. O segundo comando mantém o relógio ativo.","Resoluções comuns"),
"pl-PL": ("Krok","Wybierz obrazy","Skopiuj na Kindle","Sprawdź obraz","Uruchom zegar","Nazwa folderu jest dowolna. Zmień ścieżkę cd, jeśli użyjesz innej nazwy.","--once pokazuje obraz i kończy pracę. Druga komenda uruchamia ciągłe działanie zegara.","Typowe rozdzielczości"),
"ru-RU": ("Шаг","Выберите изображения","Скопируйте на Kindle","Проверьте изображение","Запустите часы","Имя папки произвольное. При другом имени измените путь в cd.","--once показывает один кадр и завершает работу. Вторая команда запускает часы постоянно.","Частые разрешения"),
"ar-AE": ("الخطوة","اختر الصور","انسخ إلى Kindle","اختبر صورة","شغّل الساعة","اسم المجلد اختياري. غيّر مسار cd إذا استخدمت اسمًا آخر.","يعرض --once صورة واحدة ثم ينتهي. الأمر الثاني يبقي الساعة تعمل.","دقات شائعة"),
"he-IL": ("שלב","בחירת תמונות","העתקה ל-Kindle","בדיקת תמונה","הפעלת השעון","שם התיקייה לבחירתכם. אם שיניתם אותו, עדכנו את נתיב cd.","--once מציג תמונה אחת ומסתיים. הפקודה השנייה משאירה את השעון פועל.","רזולוציות נפוצות"),
"ja-JP": ("手順","画像を選ぶ","Kindle にコピー","画像を試す","時計を開始","フォルダー名は自由です。別の名前なら cd のパスを変更します。","--once は画像を1枚表示して終了します。2番目のコマンドは時計を動かし続けます。","主な解像度"),
"ko-KR": ("단계","이미지 선택","Kindle에 복사","이미지 시험","시계 시작","폴더 이름은 자유입니다. 다른 이름이면 cd 경로를 바꾸세요.","--once는 이미지 한 장을 표시하고 종료합니다. 두 번째 명령은 시계를 계속 실행합니다.","일반 해상도"),
"zh-CN": ("步骤","选择图片","复制到 Kindle","测试图片","启动时钟","文件夹名称可自定。使用其他名称时请修改 cd 路径。","--once 显示一张图片后退出。第二条命令让时钟持续运行。","常见分辨率"),
"eo": ("Paŝo","Elekti bildojn","Kopii al Kindle","Provi bildon","Lanĉi horloĝon","La dosieruja nomo estas libera. Ŝanĝu la cd-vojon se la nomo malsamas.","--once montras unu bildon kaj finiĝas. La dua komando tenas la horloĝon funkcianta.","Oftaj distingivoj")
}
assert set(labels) == set(languages)
plugin_copy = {
    "es-ES": "Copiá literatureclock.koplugin a koreader/plugins/ en el Kindle.",
    "en-US": "Copy literatureclock.koplugin to koreader/plugins/ on the Kindle.",
    "en-GB": "Copy literatureclock.koplugin to koreader/plugins/ on the Kindle.",
    "de-DE": "Kopiere literatureclock.koplugin nach koreader/plugins/ auf dem Kindle.",
    "fr-FR": "Copiez literatureclock.koplugin dans koreader/plugins/ sur le Kindle.",
    "it-IT": "Copia literatureclock.koplugin in koreader/plugins/ sul Kindle.",
    "pt-BR": "Copie literatureclock.koplugin para koreader/plugins/ no Kindle.",
    "pt-PT": "Copie literatureclock.koplugin para koreader/plugins/ no Kindle.",
    "pl-PL": "Skopiuj literatureclock.koplugin do koreader/plugins/ na Kindle.",
    "ru-RU": "Скопируйте literatureclock.koplugin в koreader/plugins/ на Kindle.",
    "ar-AE": "انسخ literatureclock.koplugin إلى koreader/plugins/ على Kindle.",
    "he-IL": "העתיקו literatureclock.koplugin אל koreader/plugins/ ב-Kindle.",
    "ja-JP": "literatureclock.koplugin を Kindle の koreader/plugins/ にコピーします。",
    "ko-KR": "literatureclock.koplugin을 Kindle의 koreader/plugins/에 복사하세요.",
    "zh-CN": "将 literatureclock.koplugin 复制到 Kindle 的 koreader/plugins/。",
    "el-GR": "Αντέγραψε το literatureclock.koplugin στο koreader/plugins/ του Kindle.",
    "eo": "Kopiu literatureclock.koplugin al koreader/plugins/ en la Kindle.",
}
multiple_notes = json.loads((root / "scripts/multiple-clocks-notes.json").read_text(encoding="utf-8"))
assert set(multiple_notes) == set(languages)
assert set(plugin_copy) == set(languages)
for code, entry in languages.items():
    _, transfer, run, limits, stop = steps[code]
    step, choose, copy, test, start, path_note, mode_note, resolutions = labels[code]
    folder = docs / entry["route"] if entry["route"] else docs
    prefix = "/" + entry["route"] if entry["route"] else ""
    (before, requirements, preparation, troubleshooting, checks, reference, connect,
     language_title, language_note, koreader_title, koreader_note, usage_title, copy_note,
     usage, sleep_title, sleep_note, photo_caption, menu_caption, tools_caption,
     alive_caption, output_title, output_note, prepare_title, prepare_note,
     generate_title, generate_note, optional_title, design_note, preview_note,
     open_title, open_note, launch_title, launch_note) = notes[code]
    preview_note = preview_note.replace("es-ES", code)
    def figure(filename, caption):
        return f"""<figure>
  <img src="/kindle/{filename}" alt="{html.escape(caption, quote=True)}" width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>{html.escape(caption)}</figcaption>
</figure>"""
    # Keep activation of the clock in the final step.
    launch_sentences = {
        "es-ES": "Después abrí Literature Clock.",
        "en-US": "Then open Literature Clock.",
        "en-GB": "Then open Literature Clock.",
        "de-DE": "Öffne dann Literature Clock.",
        "fr-FR": "Ouvrez ensuite Literature Clock.",
        "it-IT": "Poi apri Literature Clock.",
        "pt-BR": "Depois abra Literature Clock.",
        "pt-PT": "Depois abra Literature Clock.",
        "pl-PL": "Następnie otwórz Literature Clock.",
        "ru-RU": "Затем откройте Literature Clock.",
        "ar-AE": "ثم افتح Literature Clock.",
        "he-IL": "לאחר מכן פתחו Literature Clock.",
        "ja-JP": "その後 Literature Clock を開きます。",
        "ko-KR": "이후 Literature Clock을 여세요.",
        "zh-CN": "然后打开 Literature Clock。",
        "el-GR": "Μετά ανοίξτε Literature Clock.",
        "eo": "Poste malfermu Literature Clock.",
    }
    sleep_note = sleep_note.replace(launch_sentences[code], "").replace("  ", " ").strip()
    text_guide = "/guide/text-clock" if code == "es-ES" else "/en/guide/text-clock"
    guide = f"""# Kindle

## {entry['ui']['textClock']}

{intros[code][3]}

[{entry['ui']['textClock']}]({text_guide})

<details>
<summary>{groups[code][0]} · {entry['ui']['kindle']}</summary>

## {before}

{requirements_by_language[code]}

## {step} 1 · {acquire[code][0]}

[{groups[code][0]}]({prefix}/guide/cli) · [{entry['ui']['releases']}]({prefix}/guide/releases)

::: info
{multiple_notes[code][1]}
:::

## {step} 2 · {copy}

{copy_notes[code]}

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    {code}/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

{plugin_copy[code]}

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

## {step} 3 · {open_title}

{open_note}

## {step} 4 · {launch_title}

{launch_note}

{figure("koreader-clock-menu.png", menu_caption)}

{figure("paperwhite-1.jpg", photo_caption)}

{koreader_note}

<details>
<summary>{html.escape(troubleshooting)}</summary>

{checks}

</details>

[{reference} · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)

</details>
"""
    (folder / "guide/kindle.md").write_text(guide, encoding="utf-8")
