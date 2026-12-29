# Kaggle Intro to SQL — queries from the course, runnable locally

## English

**Course:** Kaggle Learn: Intro to SQL (completed 29 December 2026).

**What was built:** The course's five topics as real SQL against a local SQLite database: SELECT/FROM/WHERE, GROUP BY with HAVING and COUNT, ORDER BY with LIMIT, AS and a WITH common table expression, and a LEFT JOIN that keeps authors with no stories. `schema.sql` is a small Hacker News style schema; `queries.sql` holds the queries; `run_queries.py` executes them and prints the rows.

**How to run it:**
```bash
python3 run_queries.py
python3 -m unittest -v
```

**What was tested:** 6 unit tests: all five queries parse and return rows, the WHERE filter, the per-author aggregation, the ordering, the CTE ranking and the outer join. All passing.

## العربية

**الكورس:** Kaggle Learn: Intro to SQL (خلص ٢٩ ديسمبر ٢٠٢٦).

**اللي اتبني:** مواضيع الكورس الخمسة كـSQL حقيقي على قاعدة SQLite محلية: SELECT/WHERE، GROUP BY مع HAVING وCOUNT، ORDER BY مع LIMIT، AS وWITH، وLEFT JOIN بيحافظ على المؤلفين اللي مالهمش قصص. ملف schema.sql فيه سكيما صغيرة على نمط Hacker News، وqueries.sql فيه الاستعلامات، وrun_queries.py بيشغّلها ويطبع النتايج.

**طريقة التشغيل:**
```bash
python3 run_queries.py
python3 -m unittest -v
```

**اللي اتجرب:** ٦ اختبارات: الخمس استعلامات بتشتغل وبترجع صفوف، فلترة WHERE، التجميع لكل مؤلف، الترتيب، ترتيب الـCTE، والـouter join. كلها ناجحة.
