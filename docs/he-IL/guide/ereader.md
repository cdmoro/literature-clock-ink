# E-reader

להתקנת Literature Clock על קורא אלקטרוני, השעון משתמש בתוסף של KOReader. נדרש מכשיר עם KOReader מותקן ופועל, כגון Kindle, Kobo או PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## דוגמת התקנה ב-Kindle

דוגמה זו נבדקה על Kindle. התוסף משתמש בנתיב /mnt/us/LiteratureClock. הנתיב והשהיה עדיין דורשים התאמה ובדיקה ב-Kobo וב-PocketBook.

### לפני שמתחילים

דרושים Kindle עם KOReader פעיל, כבל USB להעברת נתונים ומחשב. טענו את Kindle וגבו את הקבצים.

### שלב 1 · קבלת התמונות

בחרו עיצוב שעון ליצירת אוסף או הורדת תמונות לחבילה בסיסית. כשיש לכם את התיקיות LiteratureClock ו-literatureclock.koplugin, המשיכו לשלב 2.

- [עיצוב השעון](/he-IL/design-your-clock)
- [הורדת תמונות](/he-IL/guide/releases)

::: info
אם התוסף כבר מעודכן, העתיקו אותו שוב רק כשיש עדכון. להתקנה או שינוי של שעון, העתיקו את התמונות וההגדרות שלו.
:::

### שלב 2 · העתקה ל-Kindle

חברו את Kindle ב-USB. פתחו את תיקיית ה-ZIP שחולצה או את תיקיית הפלט של היצירה. שם נמצאות שתי התיקיות להעתקה.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    he-IL/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

העתיקו literatureclock.koplugin אל koreader/plugins/ ב-Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### שלב 3 · פתיחת KOReader

הוציאו את Kindle בבטחה מהמחשב. פתחו KOReader ממסך הבית של Kindle. אם משתמשים ב-KUAL בחרו שם KOReader. אם היה פתוח בזמן ההעתקה, סגרו ופתחו שוב לזיהוי התוסף.

### שלב 4 · שמירת Kindle ער

ב-KOReader פתחו כלים (🔧) → כלים נוספים → Keep alive. געו ב-Stay alive כדי להשאיר את Kindle ער לאחר סגירת ההודעה. לחזרה לשינה רגילה פתחו Keep alive ובחרו Close. הדבר צורך יותר סוללה. אם KOReader נסגר באופן בלתי צפוי, פתחו Keep alive ולחצו Close. בדקו שהזמן מתקדם ללא מגע במסך.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="פתחו More tools בלשונית הכלים." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>פתחו More tools בלשונית הכלים.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive מופעל בתפריט הכלים." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive מופעל בתפריט הכלים.</figcaption>
</figure>

### שלב 5 · פתיחת Literature Clock

בתפריט KOReader געו ב-Literature Clock. השעון מציג תמונה לפי השעה הנוכחית ב-Kindle. געו במסך להשהיה, המשך או יציאה.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="תפריט KOReader עם השם הקודם." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>תפריט KOReader עם השם הקודם.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 מציג את Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 מציג את Literature Clock.</figcaption>
</figure>

סיימתם. השעון פועל ללא מחשב מחובר. המתינו כמה דקות ובדקו שהשעה מתקדמת.

<details>
<summary>בדיקה ופתרון בעיות</summary>

בדקו את LiteratureClock/player.conf והתמונות בשורש Kindle ואת התוסף בתיקיית plugins של KOReader. הפעילו מחדש את KOReader. אם השעה שגויה בדקו את זמן המכשיר בהגדרות Kindle. אם התמונה קפואה בדקו שינה.

</details>

[מדריך מקור · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

## התקנת כמה שעונים

תוסף אחד מאפשר לבחור שעונים שונים ב-KOReader. לכל שעון תמונות והגדרות משלו.

1. צרו כל שעון עם --clock-name שונה. אפשר להשתמש באותה תיקיית פלט.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. העתיקו את LiteratureClock ל-Kindle ומזגו עם התיקייה הקיימת. השעונים כבר נמצאים ב-LiteratureClock/clocks.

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

3. KOReader מחליף מקפים וקווים תחתונים בשם התיקייה ברווחים. english_dark מוצג בתור english dark.

4. פתחו KOReader → Literature Clock ובחרו שעון. player.conf תקין ישירות ב-LiteratureClock יופיע גם כשעון ברירת המחדל.

