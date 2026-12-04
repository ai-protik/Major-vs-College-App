# Does Your Major Matter More Than Your College? (Streamlit app)

This is the web app for my DS 201 final project (Principles of Data Science, Fall 2026, Lafayette College).

**Author:** A I Sufian Murad Protik

**Live app:** https://major-vs-college.streamlit.app/

**Data and analysis code:** https://github.com/ai-protik/Major-vs-College-Analysis

The app looks at 24,822 U.S. bachelor’s programs and asks how much of the variation in early career earnings goes with the **major** and how much goes with the **college’s traits**. The data is from College Scorecard (October 15, 2026 release). The app is also my write up for the project, so every page has a chart and a written takeaway.

## Key features

* **Explore a major (interactive).** Pick a major family and a major and you see every college’s earnings for it as dots, with the national 25th to 75th percentile shaded behind them. Hovering shows the college and how many graduates the number is based on, and you can highlight up to three colleges to compare.
* **Major vs. college.** Held out R² for three models (major only, college traits only, both), tested on colleges the models never saw, with the range across five different splits.
* **Does it depend on the field?** How much the college traits add inside computer science, business, engineering, visual and performing arts, and four humanities and social science fields (English, history, foreign languages, psychology).
* **Public vs. private.** A Mann Whitney U test in computer science and OLS regressions that add controls step by step. The private advantage flips once similar colleges are compared.
* **Predicting high earners.** Accuracy for logistic regression and a decision tree, a confusion matrix, and feature importance.
* **4 vs. 7 years out.** Whether the main result still holds seven years after finishing.
* **Data, limitations, and ethics.** What the data is, the cleaning steps with counts, who is missing from it, and ethical considerations.
* A **Lafayette case study** and a **Conclusions** page (key insights, limitations, references).

## Repository structure

```
├── streamlit_app.py        main file: sidebar menu, loads the data once, shows the chosen page
├── analysis.py             all the models and tests (same file as src/analysis.py in my analysis repo)
├── utils/
│   └── shared.py           cached data and model results, colors, chart style, small helpers
├── views/                  one file per page
│   ├── home.py                 overview: title, author, question, short answer
│   ├── data_and_ethics.py      data, limitations, ethical considerations
│   ├── explore.py              interactive major explorer
│   ├── methods.py              approach
│   ├── major_vs_college.py     main result
│   ├── fields.py               result by field
│   ├── public_private.py       public vs. private result
│   ├── classification.py       classification result
│   ├── seven_years.py          4 vs. 7 year comparison
│   ├── lafayette.py            Lafayette case study
│   └── conclusions.py          key insights, limitations, references
├── data/
│   ├── programs.csv                cleaned analysis table (24,822 programs)
│   └── reporting_rate_by_size.csv  percent of programs that report earnings, by size
├── .streamlit/config.toml  theme colors
└── requirements.txt
```

The two data files come from the cleaning notebook in the analysis repo (`notebooks/01_data_cleaning.ipynb`).

## How it works

* `utils/shared.py` loads the data and runs all the models **one time** with `st.cache_data`. The first load takes about 20 seconds and after that the pages switch right away.
* The numbers in the text are calculated from the results instead of typed in, so the writing always matches the charts.
* The models are tested with an 80/20 split **by institution**, which means they are scored on colleges they never saw.

## Run it locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

It opens at http://localhost:8501.

## Deploy on Streamlit Community Cloud

1. Push this repo to GitHub as a public repo.
2. Go to https://share.streamlit.io, sign in with GitHub, and click **Create app**.
3. Pick this repo, branch `main`, and main file `streamlit_app.py`, then click **Deploy**.
