# יצירת תמונות

## יצירה בעיצוב הבסיסי

כדי ליצור תמונות בעיצוב ברירת המחדל, הריצו פקודה זו בתיקיית הפרויקט. תיווצר תמונה לכל דקה בשפה שנבחרה בתוך images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales he-IL
```

## אפשרויות CLI מתקדמות

המדריך המתקדם מסביר איך ליצור שעוני תמונות מהמסוף. לשימוש רגיל, עצבו והורידו שעון טקסט דרך האתר.

[CLI](/he-IL/guide/cli)

<a id="interactive-preview"></a>

## תצוגה מקדימה מקומית אינטראקטיבית

בנוסף לדוגמה המהירה של `generate`, הפקודה `python3 clock.py preview` פותחת תצוגה מקדימה מקומית ואינטראקטיבית לניסוי הגדרות ולצפייה ב־PNG בפועל.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
