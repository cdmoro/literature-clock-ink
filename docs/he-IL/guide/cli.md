# אפשרויות שורת הפקודה

העמוד מסביר את האפשרויות של clock.py. יש להשאיר את שמות האפשרויות והערכים כפי שהם בטרמינל.

```sh
python3 clock.py generate --locales he-IL
```

## מסך ופריסה

`--device` בוחר פרופיל מסך (הריצו `devices` להצגת הפרופילים). `--layout vertical|horizontal` קובע כיוון; `--width` ו־`--height` קובעים מידות מותאמות. `--body-align auto|left|center|right` מיישר את הציטוט ו־`--font-weight regular|bold` קובע את עובי הגופן. `--header` בוחר תוכן לכותרת; `--header-text` מגדיר טקסט עם `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` קובע יישור. `--attribution` ו־`--attribution-align` שולטים בהצגת הכותר והמחבר.

## גופנים

אפשר להשתמש ב־`--font serif|sans|monospace`, ב־`--google-font` עם שם משפחת גופנים מ־Google Fonts, או ב־`--local-font` עם נתיב מקומי לקובץ TTF/OTF. שתי האפשרויות לגופן מותאם אישית אינן משולבות. הורדת Google Fonts הראשונה דורשת חיבור לאינטרנט.

## רקע, מסגרת וצבעים

`--background-style` בוחר רקע מובנה (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` משתמש בתמונה מקומית מסוג PNG, JPEG או WebP (עד 10 MB ו־25 מגה־פיקסלים). `--border` בוחר מסגרת. `--theme light|dark` ו־`--display mono|color` קובעים את הלוח; `--text-color`, `--highlight-color`, `--background-color` קובעים צבעים מותאמים.

## שפות ויצירה

`--locales` מקבל קוד שפה אחד או יותר, או `all`; `--mode single|fixed|rotate` בוחר שפה קבועה או החלפה בין שפות. `--out` קובע תיקיית פלט ו־`--clock-name` את שם השעון. `--overwrite` מחליף תמונות קיימות. `--no-review` מדלג על בדיקת תמונת הדוגמה. יש להציב את `--include-unsafe` ואת `--config` לפני תת־הפקודה.

אם `--locales` לא צוין וקובץ הפרויקט מוגדר לבחירה אוטומטית, שפת המערכת תשמש אם היא נתמכת; אחרת תיבחר אנגלית בריטית (`en-GB`).

`--footer-style` היא אפשרות תאימות ישנה לעיצובים קודמים.

## פקודות נוספות

`sample` יוצר תמונה אחת; `preview` פותח תצוגה אינטראקטיבית (`--port` משנה את הפורט). `export` מייצא את הקטלוג, `frame` מדפיס נתיב לתמונה, `devices` ו־`languages` מציגות רשימות, ו־`validate` מציג את ההגדרות.

אפשרויות תת־פקודה: `sample` מקבלת `--out` ו־`--time`; `preview` מקבלת `--port`; `export` מקבלת `--out`; `frame` דורשת `--time` ומקבלת `--dir`.

```sh
python3 clock.py generate --locales he-IL
```
