"""Write the coming-soon e-ink guide in each documentation language."""
import json
from pathlib import Path

docs = Path(__file__).resolve().parents[1] / "docs"
languages = json.loads((docs / ".vitepress/i18n.json").read_text())
messages = {
"es-ES": ("Próximamente", "Esta guía para pantallas e-ink independientes está en preparación. Todavía no hay un reproductor para cada panel.", "¿Tenés una pantalla o un controlador? Compartí tu experiencia o colaborá con una guía."),
"en-US": ("Coming soon", "This guide for standalone e-ink displays is being prepared. A player is not yet available for every panel.", "Have a display or controller? Share your experience or contribute a guide."),
"en-GB": ("Coming soon", "This guide for standalone e-ink displays is being prepared. A player is not yet available for every panel.", "Have a display or controller? Share your experience or contribute a guide."),
"de-DE": ("Demnächst", "Diese Anleitung für eigenständige E-Ink-Displays ist in Arbeit. Noch gibt es keinen Player für jedes Panel.", "Hast du ein Display oder einen Controller? Teile deine Erfahrungen oder hilf mit einer Anleitung."),
"el-GR": ("Σύντομα", "Ο οδηγός για ανεξάρτητες οθόνες e-ink ετοιμάζεται. Δεν υπάρχει ακόμη πρόγραμμα για κάθε πάνελ.", "Έχεις οθόνη ή ελεγκτή; Μοιράσου την εμπειρία σου ή βοήθησε με έναν οδηγό."),
"fr-FR": ("Bientôt disponible", "Ce guide pour les écrans e-ink indépendants est en préparation. Il n’existe pas encore de lecteur pour chaque panneau.", "Vous avez un écran ou un contrôleur ? Partagez votre expérience ou contribuez à un guide."),
"it-IT": ("Prossimamente", "La guida per schermi e-ink indipendenti è in preparazione. Non esiste ancora un lettore per ogni pannello.", "Hai uno schermo o un controller? Condividi la tua esperienza o contribuisci alla guida."),
"pt-BR": ("Em breve", "Este guia para telas e-ink independentes está em preparação. Ainda não há um leitor para cada painel.", "Tem uma tela ou controlador? Compartilhe sua experiência ou contribua com um guia."),
"pt-PT": ("Brevemente", "Este guia para ecrãs e-ink independentes está em preparação. Ainda não há um leitor para cada painel.", "Tem um ecrã ou controlador? Partilhe a sua experiência ou contribua com um guia."),
"pl-PL": ("Wkrótce", "Poradnik dla niezależnych ekranów e-ink jest w przygotowaniu. Nie ma jeszcze odtwarzacza dla każdego panelu.", "Masz ekran lub kontroler? Podziel się doświadczeniem lub pomóż napisać poradnik."),
"ru-RU": ("Скоро", "Руководство для отдельных e-ink экранов готовится. Пока проигрыватель есть не для каждой панели.", "Есть экран или контроллер? Поделитесь опытом или помогите с руководством."),
"ar-AE": ("قريبًا", "دليل شاشات الحبر الإلكتروني المستقلة قيد الإعداد. لا يتوفر مشغل لكل لوحة بعد.", "هل لديك شاشة أو وحدة تحكم؟ شارك تجربتك أو ساهم في الدليل."),
"he-IL": ("בקרוב", "המדריך למסכי דיו אלקטרוני עצמאיים בהכנה. עדיין אין נגן לכל לוח.", "יש לכם מסך או בקר? שתפו ניסיון או תרמו למדריך."),
"ja-JP": ("近日公開", "独立型電子ペーパーのガイドは準備中です。すべてのパネル用のプレーヤーはまだありません。", "画面やコントローラーをお持ちですか？経験の共有やガイドへの協力をお願いします。"),
"ko-KR": ("곧 공개", "독립형 e-ink 화면 안내를 준비 중입니다. 아직 모든 패널용 플레이어가 있는 것은 아닙니다.", "화면이나 컨트롤러가 있나요? 경험을 공유하거나 안내 작성에 참여해 주세요."),
"zh-CN": ("即将推出", "独立电子墨水屏指南正在准备中。目前尚无适用于每种面板的播放器。", "你有屏幕或控制器吗？欢迎分享经验或协助编写指南。"),
"eo": ("Baldaŭ", "La gvidilo por memstaraj e-ink-ekranoj estas preparata. Ankoraŭ ne ekzistas ludilo por ĉiu panelo.", "Ĉu vi havas ekranon aŭ regilon? Kunhavigu sperton aŭ kontribuu al la gvidilo.")
}
assert set(messages) == set(languages)
for code, entry in languages.items():
    soon, description, invite = messages[code]
    folder = docs / entry["route"] if entry["route"] else docs
    (folder / "guide/eink.md").write_text(
        f"# {entry['ui']['eink']}\n\n## {soon}\n\n{description}\n\n{invite}\n\n"
        "[GitHub](https://github.com/cdmoro/literature-clock-ink/issues/new)\n",
        encoding="utf-8")
