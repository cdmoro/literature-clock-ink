// Font and decoration controls shared by the localized showcases.
const labels: Record<string, string[]> = {
  'es-ES': ['Agregar Google Font','Fuente local','Fondo','Liso','Papel','Líneas','Puntos','Foto propia','Quitar foto','Borde','Sin borde','Fino','Doble','Advertencia: pueden faltar caracteres en','La cobertura es aproximada. Se respetará la fuente elegida.','Necesitás conexión para cargar Google Fonts.'],
  'en-GB': ['Add Google Font','Local font','Background','Plain','Paper','Lines','Dots','Your photo','Remove photo','Border','None','Thin','Double','Warning: characters may be missing for','Coverage is approximate. Your chosen font will be used.','Google Fonts requires an internet connection.'],
  'en-US': ['Add Google Font','Local font','Background','Plain','Paper','Lines','Dots','Your photo','Remove photo','Border','None','Thin','Double','Warning: characters may be missing for','Coverage is approximate. Your chosen font will be used.','Google Fonts requires an internet connection.'],
  'pt-BR': ['Adicionar Google Font','Fonte local','Fundo','Liso','Papel','Linhas','Pontos','Sua foto','Remover foto','Borda','Sem borda','Fina','Dupla','Aviso: podem faltar caracteres em','A cobertura é aproximada. A fonte escolhida será usada.','O Google Fonts requer conexão com a internet.'],
  'pt-PT': ['Adicionar Google Font','Tipo de letra local','Fundo','Liso','Papel','Linhas','Pontos','Fotografia própria','Remover foto','Borda','Sem borda','Fina','Dupla','Aviso: podem faltar caracteres em','A cobertura é aproximada. Será usada a fonte escolhida.','O Google Fonts requer ligação à Internet.'],
  'de-DE': ['Google Font hinzufügen','Lokale Schrift','Hintergrund','Einfarbig','Papier','Linien','Punkte','Eigenes Foto','Foto entfernen','Rand','Keiner','Dünn','Doppelt','Warnung: Zeichen fehlen möglicherweise für','Die Abdeckung ist ungefähr. Die gewählte Schrift wird verwendet.','Google Fonts benötigt eine Internetverbindung.'],
  'fr-FR': ['Ajouter une Google Font','Police locale','Fond','Uni','Papier','Lignes','Points','Votre photo','Retirer la photo','Bordure','Aucune','Fine','Double','Attention : caractères potentiellement absents pour','La couverture est approximative. La police choisie sera utilisée.','Google Fonts nécessite une connexion Internet.'],
  'it-IT': ['Aggiungi Google Font','Font locale','Sfondo','Uniforme','Carta','Linee','Punti','Foto personale','Rimuovi foto','Bordo','Nessuno','Sottile','Doppio','Attenzione: potrebbero mancare caratteri per','La copertura è approssimativa. Verrà usato il font scelto.','Google Fonts richiede una connessione Internet.'],
  'pl-PL': ['Dodaj Google Font','Lokalna czcionka','Tło','Jednolite','Papier','Linie','Kropki','Własne zdjęcie','Usuń zdjęcie','Obramowanie','Brak','Cienkie','Podwójne','Uwaga: mogą brakować znaki dla','Pokrycie jest przybliżone. Wybrana czcionka zostanie użyta.','Google Fonts wymaga połączenia z internetem.'],
  'ru-RU': ['Добавить Google Font','Локальный шрифт','Фон','Однотонный','Бумага','Линии','Точки','Своё фото','Удалить фото','Рамка','Без рамки','Тонкая','Двойная','Возможно отсутствие символов для','Покрытие приблизительное. Выбранный шрифт будет использован.','Для Google Fonts требуется подключение к интернету.'],
  'el-GR': ['Προσθήκη Google Font','Τοπική γραμματοσειρά','Φόντο','Απλό','Χαρτί','Γραμμές','Κουκκίδες','Δική σας φωτογραφία','Αφαίρεση φωτογραφίας','Περίγραμμα','Κανένα','Λεπτό','Διπλό','Προσοχή: ίσως λείπουν χαρακτήρες για','Η κάλυψη είναι κατά προσέγγιση. Θα χρησιμοποιηθεί η επιλεγμένη γραμματοσειρά.','Το Google Fonts χρειάζεται σύνδεση στο διαδίκτυο.'],
  'ja-JP': ['Google フォントを追加','ローカルフォント','背景','単色','紙','線','点','自分の写真','写真を削除','枠','なし','細い','二重','文字が不足する可能性があります','対応範囲は概算です。選択したフォントを使用します。','Google Fonts の利用にはインターネット接続が必要です。'],
  'ko-KR': ['Google 글꼴 추가','로컬 글꼴','배경','단색','종이','선','점','내 사진','사진 제거','테두리','없음','얇게','이중','문자가 없을 수 있습니다','지원 범위는 대략적입니다. 선택한 글꼴을 사용합니다.','Google Fonts를 사용하려면 인터넷 연결이 필요합니다.'],
  'zh-CN': ['添加 Google 字体','本地字体','背景','纯色','纸张','线条','圆点','自己的照片','移除照片','边框','无','细','双线','以下语言可能缺少字符','覆盖范围为估算。将使用所选字体。','使用 Google Fonts 需要连接网络。'],
  'ar-AE': ['إضافة خط Google','خط محلي','الخلفية','سادة','ورق','خطوط','نقاط','صورتك','إزالة الصورة','الإطار','بدون','رفيع','مزدوج','تحذير: قد تنقص محارف للغات','التغطية تقريبية. سيُستخدم الخط المختار.','يتطلب استخدام Google Fonts اتصالًا بالإنترنت.'],
  'he-IL': ['הוספת גופן Google','גופן מקומי','רקע','אחיד','נייר','קווים','נקודות','תמונה משלך','הסרת תמונה','מסגרת','ללא','דקה','כפולה','ייתכן שחסרים תווים עבור','הכיסוי משוער. הגופן שנבחר ישמש בכל מקרה.','השימוש ב־Google Fonts דורש חיבור לאינטרנט.'],
  'eo': ['Aldoni Google-tiparon','Loka tiparo','Fono','Unukolora','Papero','Linioj','Punktoj','Via foto','Forigi foton','Rando','Neniu','Maldika','Duobla','Averto: eble mankas signoj por','La kovrado estas proksimuma. La elektita tiparo estos uzata.','Google Fonts bezonas retkonekton.']
}
export function designLabel(locale: string, index: number) {
  return (labels[locale] || labels['en-US'])[index]
}

const artLabels: Record<string, string[]> = {
  'es-ES': ['Botánico','Olas','Paisaje','Ornamental','Art déco'],
  'en-US': ['Botanical','Waves','Landscape','Ornamental','Art deco'],
  'en-GB': ['Botanical','Waves','Landscape','Ornamental','Art deco'],
  'pt-BR': ['Botânico','Ondas','Paisagem','Ornamental','Art déco'],
  'pt-PT': ['Botânico','Ondas','Paisagem','Ornamental','Art déco'],
  'de-DE': ['Botanisch','Wellen','Landschaft','Ornamental','Art déco'],
  'fr-FR': ['Botanique','Vagues','Paysage','Ornemental','Art déco'],
  'it-IT': ['Botanico','Onde','Paesaggio','Ornamentale','Art déco'],
  'pl-PL': ['Botaniczny','Fale','Krajobraz','Ozdobny','Art déco'],
  'ru-RU': ['Ботаника','Волны','Пейзаж','Орнамент','Ар-деко'],
  'el-GR': ['Βοτανικό','Κύματα','Τοπίο','Διακοσμητικό','Αρ ντεκό'],
  'ja-JP': ['植物','波','風景','装飾','アールデコ'],
  'ko-KR': ['식물','파도','풍경','장식','아르데코'],
  'zh-CN': ['植物','波浪','风景','花饰','装饰艺术'],
  'ar-AE': ['نباتات','أمواج','منظر طبيعي','مزخرف','آرت ديكو'],
  'he-IL': ['צמחים','גלים','נוף','מעוטר','אר דקו'],
  'eo': ['Planta','Ondoj','Pejzaĝo','Ornama','Artdekoro']
}
export function artLabel(locale: string, index: number) {
  return (artLabels[locale] || artLabels['en-US'])[index]
}
