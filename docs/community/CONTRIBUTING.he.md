<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. זהו מחקר סימולציה שהמספרים שפורסמו בו נובעים מהרצות עם זרע (seed) קבוע, ולכן כמה כללים שונים מאלה של פרויקט רגיל.

## הכנה

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # Python 3.10, 3.11 or 3.12; ruff is pinned in this file
```

## שער האיכות

לאחר כל שינוי, כל השלבים הבאים חייבים לעבור בהצלחה (אלו השלבים שמערכת ה־CI מריצה):

```bash
ruff check src/ tests/ scripts/ assets/
pytest tests/ assets/brand -v --tb=short
python -m src.main   # the full run; the CI runs a 5-second version of it
```

## כללים

1. **אפשר להתחקות אחר מקורו של כל מספר שפורסם עד להרצה עם זרע קבוע.** הטבלה ב-README באה מהקובץ `output/multi_seed.json`, שנוצר על ידי `python scripts/multi_seed.py` (זרעים 42 עד 51). צרו אותו מחדש; לעולם אל תערכו אותו ידנית. אם מספר משתנה, הסבירו את הסיבה ב-pull request. פונקציונליות חדשה (סקריפט, בדיקת אימות, איור) מגיעה עם בדיקה ב-`tests/`, שנוספה באותו pull request; ה-CI מריץ את הסוויטה בכל pull request.
2. **לעולם אל תכתבו מחדש את הגרסה הארכיונית.** גרסה 1.0.0 (התגית `v1.0.0`, DOI 10.5281/zenodo.19244059) נשארת כפי שנשמרה בארכיון; תיקון נכנס ב-commit חדש, עם הסיבה, בלי לשנות את הגרסה שבארכיון.
3. **שמרו על הרצות דטרמיניסטיות.** גם לאחר שינוי בסימולציה, אותו זרע חייב להניב את אותה תוצאה, ושינוי בהתנהגות מחייב בדיקה ב-`tests/test_simulation.py`.
4. **אין מידע פרטי.** אין נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות; החריג היחיד הוא המטא-נתונים הציבוריים של המחבר.

## מה מתקבל בברכה

אפשר לפתוח issue ציבורי בנוגע לפקודה מהתיעוד שנכשלת, לאיור או למספר שאינם תואמים למה שהקוד מפיק, לבעיית תלויות או למחלוקת על המידול.

## Pull requests

תארו במספר שורות מה השתנה ומדוע. שמרו על commits קטנים; הודעות ה-commit באנגלית, בציווי, עם כותרת של 50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

עצם הגשת התרומה מהווה הסכמה לכך שהתרומה תורשה ברישיון Apache-2.0, כמפורט ב־`LICENSE`.

## אבטחה

דווחו על פגיעויות באופן פרטי; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](CODE_OF_CONDUCT.he.md).
