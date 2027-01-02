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

## שעון טקסט ל-KOReader

עצבו שעון טקסט והורידו אותו ל-KOReader. אין צורך ב-Python.

[שעון טקסט ל-KOReader](/en/guide/text-clock)

## דוגמת התקנה ב-Kindle

דוגמה זו נבדקה על Kindle. התוסף משתמש בנתיב /mnt/us/LiteratureClock. הנתיב והשהיה עדיין דורשים התאמה ובדיקה ב-Kobo וב-PocketBook.

[Kindle](/he-IL/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>אפשרויות CLI מתקדמות</summary>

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


</details>
