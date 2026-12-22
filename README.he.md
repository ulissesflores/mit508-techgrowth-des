<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" alt="TechGrowth DES: בפרץ החורג מהקיבולת, רוב האירועים אינם עומדים ב-SLA של 300 ms. הניצולת בפרץ היא 1.08, שיעור האירועים שעומדים ב-SLA הוא 19.1% וממוצע ה-p99 הוא 3.9 s, בטווח שבין 2.5 ל-6.0 s בהתאם לזרע" width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

**סימולציית אירועים בדידים של צינור עיבוד נתונים Kafka → Flink → Iceberg בפרץ של Black Friday ובמצבי פיצול רשת בסגנון PACELC, עם עשרה זרעים שממחישים כמה מעט מוכיחה הרצה אחת.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244058.svg)](https://doi.org/10.5281/zenodo.19244058)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

</div>

> [!IMPORTANT]
> **ממצא.** במודל זה הפרץ חורג מהקיבולת (ניצולת של ⁦1.08⁩), ולכן כמות העבודה הממתינה נוטה לגדול
> במהלך הפרץ. בתרחיש שנמשך ⁦60⁩ שניות, ⁦19.1%⁩ מהאירועים שהושלמו עומדים ב-SLA של ⁦300 ms⁩ (ממוצע של הזרעים
> ⁦42⁩ עד ⁦51⁩), וזמן ההשהיה הממוצע באחוזון p99 הוא ⁦3.9 s⁩. באותה תצורה מתקבל p99 שנע בין ⁦2.5 s⁩ ל-⁦6.0 s⁩ כתלות
> בזרע בלבד, פער של פי ⁦2.4⁩. מספר שמתקבל מזרע אחד אינו בגדר תוצאה. המודל אינו מפריד בין התרומות
> של עומס היתר, פיצולי הרשת והשונות בזמני השירות לאי-עמידה ב-SLA.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img src="assets/brand/cards-he-light.svg" alt="ארבעה תאים: 19.1% מהאירועים שהושלמו עומדים ב-SLA של 300 ms בתרחיש שנמשך 60 s. זמן ההשהיה הממוצע באחוזון p99 הוא 3.9 s. הניצולת הצפויה בפרץ היא 1.08. היחס בין ערך ה-p99 הגבוה ביותר לנמוך ביותר בקרב 10 זרעים הוא 2.4x" width="900">
</picture>
</p>

> [!NOTE]
> **מקור ותיקון.** מאגר זה החל כסימולציה במסגרת קורס לתארים מתקדמים (גרסה ⁦1.0.0⁩,
> שנשמרה בארכיון ב-⁦[10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)⁩). בגרסה זו התצורה הבטיחה עמידה של ⁦100%⁩ ב-SLA
> (יעד של ⁦300 s⁩ בתוך אופק של ⁦60 s⁩), העומס בזמן הפרץ חרג
> מהקיבולת (ניצולת של ⁦1.08⁩, מצב שאינו ״יציב״), הרכיב שתואר כ-shuffle sharding היה למעשה round-robin לפי אירוע,
> וכל נתון התקבל מזרע אחד (בקרב הזרעים ⁦42–51⁩ נע ה-p99 בין ⁦2.5 s⁩ ל-⁦6.0 s⁩). שאלת התאים
> והחלוקה למחיצות נבחנת כעת בקיבולת זהה ובאותו מדד במאמר שנרשם מראש
> *The price of isolation: when splitting a service into cells pays off*
> (DOI ⁦[10.5281/zenodo.25533200](https://doi.org/10.5281/zenodo.25533200)⁩, חבילת שחזור
> [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), מזהה DOI של הקונספט
> ⁦[10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335)⁩). הקוד המקורי
> נשמר בהיסטוריית git של מאגר זה (תג ⁦`v1.0.0`⁩), וכך גם המאמר והנספח, שנוספו אחרי
> תג זה.

## תרומת הפרויקט

1. **מודל קטן וניתן להרצה של פרץ בצינור עיבוד מבוסס תאים**: הגעות לפי תהליך פואסון, סכום זמני השירות של Flink ושל
   Iceberg בעלי התפלגות לוג-נורמלית, הקצאת round-robin ל-⁦10⁩ תאים עם ⁦14⁩ צרכנים בכל תא, הפרעה בזנב התפלגות זמני ההשהיה
   והזרקת פיצולי רשת (⁦`src/`⁩).
2. **תוצאות הכוללות את מידת השונות שלהן**: p50, p99 ושיעור העמידה ב-SLA לכל זרע מהזרעים ⁦42⁩ עד ⁦51⁩, לצד
   הממוצע על פני הזרעים ורווח סמך של ⁦95%⁩ לממוצע זה לפי התפלגות t של Student, בקובץ ⁦`output/multi_seed.json`⁩.
3. **בדיקות שאפשר להריץ בפקודה אחת**: ⁦15⁩ בדיקות של התצורה, ההקצאה, קצב ההגעה, חוק
   Little במשטר יציב ומדד העמידה ב-SLA, והרצה חוזרת שמשחזרת את הטבלה בייט אחר בייט.

## המודל במבט חטוף

<div dir="ltr">

```mermaid
flowchart LR
    A["יצרן Kafka<br/>הגעות לפי Poisson<br/>578 events/s, בפרץ 5,800"] --> B["round-robin<br/>תא = event_id mod 10"]
    B --> C["תא: 14 צרכנים<br/>תור, ואז Flink<br/>(לוג-נורמלי)"]
    C --> D["זמן פעולת ה-commit ב-Iceberg<br/>(התפלגות לוג-נורמלית)"]
    D --> E["השהיה = מההגעה עד ל-commit<br/>בהשוואה ל-SLA של 300 ms"]
    P["פיצול: תא אחד, 2 s,<br/>זמן השירות x 50 לעבודה<br/>שמתחילה בו בזמן הפיצול"] -.-> C
    T["זנב: 0.3% מהאירועים,<br/>זמן השירות x 20"] -.-> C
```

</div>

התרחיש נמשך ⁦60 s⁩: עומס נומינלי, פרץ מ-⁦15 s⁩ עד ⁦45 s⁩ ושוב עומס נומינלי. זמן השירות הממוצע,
כולל ממוצעי ההתפלגויות הלוג-נורמליות והזנב, הוא ⁦26.17 ms⁩. עם ⁦140⁩ צרכנים הקיבולת היא כ-⁦5,350⁩ events/s,
ולכן הניצולת היא ⁦0.11⁩ בפעולה נומינלית ו-⁦1.08⁩ במהלך הפרץ. זו הקיבולת ללא
פיצולי רשת. בזמן פיצול הקיבולת האפקטיבית נמוכה יותר. רוב האירועים מגיעים במהלך הפרץ, ולכן
שיעור העמידה ב-SLA בתרחיש כולו נמוך. קצב ההגעה קבוע למקטעים. במרווח שחוצה את נקודת הזמן ⁦15 s⁩
או ⁦45 s⁩ נשמר הקצב שלפיו נדגם המרווח, קירוב קל.

## התחלה מהירה

### אפשרות ⁦1⁩: Google Colab

[פתיחת ⁦`TechGrowth_DES.ipynb`⁩](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
מאפשרת להריץ אותו ללא הגדרה מוקדמת.

### אפשרות ⁦2⁩: הרצה מקומית

<div dir="ltr">

```bash
git clone https://github.com/ulissesflores/mit508-techgrowth-des.git
cd mit508-techgrowth-des

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q tests          # 15 passed
python -m src.main                 # seed 42: six figures and a report in output/
python scripts/multi_seed.py       # seeds 42-51: regenerates output/multi_seed.json
```

</div>

הרצת הפקודה האחרונה ואחריה ⁦`git diff HEAD -- output/multi_seed.json`⁩ אינה מראה שום הבדל. הטבלה שנשמרה במאגר
זהה לזו שהקוד מייצר. הדבר נבדק ב-⁦2026-12-22⁩ עם ⁦Python 3.12.12⁩, NumPy ⁦2.5.5⁩, SciPy ⁦1.18.1⁩, SimPy ⁦4.1.2⁩ ועם
Matplotlib ⁦3.11.2⁩. הקובץ ⁦`requirements.txt`⁩ מציין רק גבולות תחתונים, ובקובץ ⁦`output/experiment_provenance.json`⁩ מפורטים גבולות
הגרסאות ולא הגרסאות המותקנות.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="הקלטת מסוף: pytest מדווח על 15 בדיקות שעברו בהצלחה, multi_seed.py מדפיס את הממוצעים והטווחים, והשוואת git diff מול HEAD מוצאת שהקובץ multi_seed.json שנשמר במאגר זהה" width="800">
</picture>
</p>

### אפשרות ⁦3⁩: Docker

תמונת הקונטיינר מריצה את הסימולציה עם זרע ⁦42⁩ (⁦`python -m src.main`⁩) ואינה מפיקה את טבלת עשרת הזרעים.

<div dir="ltr">

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

</div>

## תוצאות

זרעים ⁦42–51⁩, SLA לזמן השהיה של ⁦300 ms⁩, אירועים שהושלמו בתוך אופק של ⁦60⁩ שניות:

| מדד | ממוצע | CI של ⁦95%⁩ (t של Student, n = ⁦10⁩) | טווח בין הזרעים |
|---|---|---|---|
| השהיה p50 | ⁦1,164 ms⁩ | ⁦1,087⁩ עד ⁦1,240 ms⁩ | ⁦1,020⁩ עד ⁦1,364 ms⁩ |
| השהיה p99 | ⁦3,865 ms⁩ | ⁦2,927⁩ עד ⁦4,803 ms⁩ | ⁦2,479⁩ עד ⁦5,982 ms⁩ |
| עמידה ב-SLA של ⁦300 ms⁩ | ⁦19.1%⁩ | ⁦18.0⁩ עד ⁦20.1%⁩ | ⁦17.0⁩ עד ⁦21.8%⁩ |

האחוזונים אינם כוללים את האירועים שלא הושלמו עד סוף האופק (⁦11⁩ עד ⁦111⁩ לכל זרע), ובהם
אירועים הנמצאים בשירות. הכללתם עשויה לשנות את האחוזונים לכל אחד משני הכיוונים. התרשימים והקובץ
⁦`output/relatorio_des.md`⁩ מתארים את זרע ⁦42⁩.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img src="assets/brand/chart-he-light.svg" alt="זמן ההשהיה באחוזון p99 של כל זרע בתרחיש Black Friday לעומת סף ה-SLA של 0.3 s לאירוע, בשניות: זרעים 42 עד 51 בין 2.5 ל-6.0" width="900">
</picture>
</p>

## מה נטען ומה לא

| נטען | לא נטען |
|---|---|
| בתצורה זו הפרץ חורג מהקיבולת ו-⁦19.1%⁩ מהאירועים שהושלמו עומדים ב-SLA של ⁦300 ms⁩ (ממוצע של ⁦10⁩ זרעים). | שעומס היתר לבדו גורם לאי-עמידה ביעד. אין הפרדה בין פיצולי רשת, אירועים בזנב ההתפלגות ושונות בזמני השירות. |
| שינוי הזרע בלבד מזיז את ה-p99 בין ⁦2.5 s⁩ ל-⁦6.0 s⁩, ולכן הרצה אחת אינה בגדר תוצאה. | שנערך ניתוח רגישות. הורצה תצורה אחת ועשרת הזרעים מראים שונות בדגימה ולא אי-ודאות בפרמטרים. |
| הרווח הוא רווח סמך של ⁦95%⁩ לפי התפלגות t של Student לממוצע על פני ⁦10⁩ זרעים. | שזרמי המספרים האקראיים זרים זה לזה. המצב ההתחלתי של זרם הפיצולים של זרע ⁦`s`⁩ זהה לזה של הזרם הראשי של זרע ⁦`s + 7`⁩. |
| האירועים מוקצים לתאים בשיטת round-robin לפי מספר האירוע. | שנעשה שימוש ב-shuffle sharding או בזיקה לפי מפתח, וגם אין כל טענה בנוגע לבידוד תאים. המאמר המצוטט לעיל בוחן שאלה זו. |
| פיצול מכפיל פי ⁦50⁩ את זמן השירות של עבודה שמתחילה בתא אחד במהלך ⁦2 s⁩. | שנעשית בחירה בין עקביות לזמינות. אין כאן מידול של הפשרה עצמה שמתאר PACELC. |
| זמני ההשהיה מתייחסים לאירועים שהושלמו בתוך האופק. | מה היו זמני ההשהיה של ⁦11⁩ עד ⁦111⁩ האירועים לכל זרע שלא הושלמו בתום ⁦60 s⁩, ובהם אירועים הנמצאים בשירות. |

## מבנה המאגר

<div dir="ltr">

```text
src/        simulation, configuration, and report generation
scripts/    multi-seed runs
tests/      regression checks of the simulation
output/     generated figures, per-seed results and the seed-42 report
colab/      notebook-based reproducible execution
assets/     README pictures drawn from the results (assets/brand) and terminal recordings (assets/demo)
docs/       architecture decision records and translated community files
```

</div>

## תיעוד

- ⁦[`CONTRIBUTING.md`](CONTRIBUTING.md)⁩, ⁦[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)⁩ ו-⁦[`SECURITY.md`](SECURITY.md)⁩, עם תרגומים ב-⁦[`docs/community/`](docs/community/)⁩.
- רשומות החלטה: ⁦[`docs/adr/`](docs/adr/)⁩ (בסיס לקהילה ולשרשרת האספקה, תשובות בנושא שיטות עבודה מומלצות, [תמונות README שנוצרו מהתוצאות](docs/adr/0003-readme-pictures-drawn-from-the-results.md)).
- התמונות נוצרות מחדש מתוך התוצאות באמצעות ⁦`python assets/brand/make_brand.py`⁩. הפקודה ⁦`python -m pytest assets/brand`⁩ בודקת שכל מספר המוצג בהן מגיע מהקבצים ⁦`output/multi_seed.json`⁩ ו-⁦`src/config.py`⁩.

## קרדיט

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## ציטוט

בעת שימוש במאגר זה בעבודה אקדמית או טכנית, יש לצטט את תוצר התוכנה שפורסם:

- מזהה DOI לכל הגרסאות (מפנה לגרסה האחרונה שפורסמה): ⁦[10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058)⁩. הגרסה היחידה שפורסמה עד כה היא ⁦v1.0.0⁩, ⁦[10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)⁩, הגרסה שמסמך README זה מתקן. למצב המתוקן (גרסה ⁦1.1.0⁩ במטא-נתונים) עדיין אין פרסום או DOI משלו. עד אז יש לצטט את מזהה ה-DOI של הקונספט יחד עם ה-commit שבו נעשה שימוש.
- מטא-נתונים לציטוט: [CITATION.cff](./CITATION.cff), [codemeta.json](./codemeta.json), [.zenodo.json](./.zenodo.json)

<div dir="ltr">

```bibtex
@misc{flores2026techgrowth,
  author    = {Flores, Carlos Ulisses},
  title     = {TechGrowth DES: Stochastic Simulation of Kafka-Flink-Iceberg Pipeline with PACELC Network Partition Injection},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.19244058},
  url       = {https://github.com/ulissesflores/mit508-techgrowth-des}
}
```

</div>

## רישיון

הקוד והתמונות שנוצרו כפופים לרישיון [⁦Apache-2.0⁩](LICENSE). בכותרת של רשומות ההחלטה בתיקייה ⁦`docs/adr/`⁩ מופיעה הודעת ⁦CC BY 4.0⁩.

## מקורות

מקורות היסוד כוללים את חוק Little, הפשרות של PACELC, הספרות על זנב התפלגות זמני ההשהיה ועבודות על ארכיטקטורות lakehouse ו-data mesh. המקורות המשמשים את הסימולציה מפורטים בקובץ ⁦`output/relatorio_des.md`⁩.
