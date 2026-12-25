# olist-ecommerce-analysis
An independent project using SQL and Python to work through Olist's e-commerce data and examine sales, orders, delivery performance and customer activity.
SQL · Python · HTML/JavaScript

**Data:** real, anonymised orders from [Olist's public repository](https://github.com/olist/work-at-olist-data) (MIT licence), a Brazilian marketplace. This is an independent portfolio project, not work for Olist.

## Questions
1. How did sales develop, and which categories matter most?
2. Do late deliveries go with poor reviews?
3. Where are deliveries late?
4. Do customers come back?

## Results (delivered orders, Jan 2017 to Aug 2018)
| Metric | Value |
|---|---:|
| Orders | 96,203 |
| Revenue, excluding freight | BRL 13.2 million |
| Average order value | BRL 137 |
| Late deliveries | 6.79% |
| Average review, on time / late | 4.29 / 2.27 |
| Repeat purchase within 180 days | 3.12% |

![Late deliveries and low reviews](images/late_reviews.png)
![Late deliveries by state](images/late_by_state.png)
![Monthly revenue](images/monthly_revenue.png)

See [insights/findings.md](insights/findings.md). The interactive dashboard is `dashboard/index.html` (state and year filters).

## Run it
Needs Python 3.10+ and Git.
```bash
pip install -r requirements.txt
python src/build_database.py   # downloads the data and builds SQLite
python src/analyze.py          # charts and dashboard
python -m pytest tests
```
