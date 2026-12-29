# Kindle

## לפני שמתחילים

נדרשים Kindle עם KOReader מותקן ופועל, כבל USB לנתונים ומחשב עם הפרויקט. טענו את Kindle וגבו קבצים אישיים.

## שלב 1 · בחירת תמונות

[צעדים ראשונים](/he-IL/guide/start)

הכינו Python ואת התלויות לפי מדריך ההתחלה. בחרו את פרופיל הדגם. עבור Paperwhite 2 או 3 החליפו paperwhite-1 ב-paperwhite-2 או paperwhite-3. יצירה מלאה מפיקה 1,440 תמונות לכל שפה. בדקו מקום פנוי.

רזולוציות נפוצות

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[עיצוב השעון](/he-IL/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales he-IL
```

[תצוגת Python](/he-IL/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales he-IL --out LiteraryClock
```

## שלב 2 · העתקה ל-Kindle

חברו את Kindle ב-USB ופתחו את האחסון.

העתיקו את LiteraryClock לשורש Kindle. הקובץ צריך להיות בנתיב /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    he-IL/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## בקרת מגע ב-KOReader

העתיקו את literaryclock.koplugin ישירות לתיקיית plugins של KOReader. הוציאו את Kindle והפעילו מחדש את KOReader. בחרו Literature Clock בתפריט. געו במסך להשהיה, המשך או יציאה. KUAL יכול לפתוח את KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="תפריט KOReader עם השם הקודם." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>תפריט KOReader עם השם הקודם.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## שימוש יומיומי

פתחו Literature Clock מתפריט KOReader. התוסף בוחר תמונה לפי שעון Kindle ומעדכן כל דקה בזמן פעילות. געו במסך להשהיה, המשך או יציאה. אפשר לנתק את המחשב. שינה עלולה להפסיק עדכונים. בדקו שהדקה משתנה.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 מציג את Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 מציג את Literature Clock.</figcaption>
</figure>

## שמירת Kindle ער

ב-KOReader פתחו כלים (🔧) → כלים נוספים → Keep alive. געו ב-Stay alive כדי להשאיר את Kindle ער לאחר סגירת ההודעה. לאחר מכן פתחו Literature Clock. לחזרה לשינה רגילה פתחו Keep alive ובחרו Close. הדבר צורך יותר סוללה. אם KOReader נסגר באופן בלתי צפוי, פתחו Keep alive ולחצו Close. בדקו שהזמן מתקדם ללא מגע במסך.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="פתחו More tools בלשונית הכלים." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>פתחו More tools בלשונית הכלים.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive מופעל בתפריט הכלים." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive מופעל בתפריט הכלים.</figcaption>
</figure>

## התאמת שפות

צרו אוסף נוסף עם rotate להחלפת שפות. שמרו על השם LiteraryClock ב-Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## בדיקה ופתרון בעיות

בדקו את LiteraryClock/player.conf והתמונות בשורש Kindle ואת התוסף בתיקיית plugins של KOReader. הפעילו מחדש את KOReader. אם השעה שגויה בדקו את זמן המכשיר בהגדרות Kindle. אם התמונה קפואה בדקו שינה.

[מדריך מקור · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
