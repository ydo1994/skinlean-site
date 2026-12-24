# SkinLean – קוד המקור של האתר (ענף `source`)

קראו קודם את המסמך `claude/site-handoff.md` בפרויקט skinlean ב-Claude: שם מצב העבודה העדכני.

## ענפים
- `source` – קוד הבנייה (כאן עורכים). לא לאתר.
- `preview` – תוצר הבנייה לבדיקה: https://preview.skinlean-site.pages.dev
- `main` – הגרסה הראשית ב-Cloudflare Pages: https://skinlean-site.pages.dev . **מעלים רק אחרי אישור מפורש של עידו.**
- `test5` – עותק בדיקה שבו כל הזמנה 5 ₪. לא למזג לשום ענף.
- `pixel` – ישן, כבר מוזג.

לא עורכים ידנית את ה-HTML ב-preview/main: הוא נוצר מכאן, והבנייה הבאה תדרוס שינויים.

## בנייה ובדיקה
```
pip install pillow playwright
sh build.sh                 # יוצר site2/
python3 srv.py &            # http://localhost:8031
python3 e4.py               # הזמנות דמה: 3 עמודים + מעבר ל-Grow (הרשת חסומה, לא נשלחת הזמנה אמיתית)
python3 mk5.py              # site5/ = עותק 5 ₪ (srv5.py מגיש אותו ב-8032)
```
העלאה לתצוגה: להעתיק את תוכן site2/ לענף preview, commit, push. Cloudflare בונה תוך כדקה.
ב-commit לענף source להתחיל את ההודעה ב-[CF-Pages-Skip].

## קבצים
- `catalog.py` – **רשימת המוצרים בחנות.** status: 'in' במלאי, 'soon' בקרוב.
- `store.py` – פתיח החנות, רשת המוצרים והעיצוב שלהם.
- `legal_text.py` – תקנון, משלוחים, אחריות ובטיחות, נגישות, תוספות פרטיות.
- `build4.py` – מרכיב את index / product / oil מתוך base/index.html. קישורי Grow במפה `PAY`.
- `blue4.css` – העיצוב הכחול. `localize.py` – תמונות מ-shopmedia והפניות מכתובות Shopify.
