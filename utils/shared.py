"""Stuff every page uses: the cached data and model results, colors, and chart style."""
import pandas as pd
import streamlit as st

import analysis

DATA_DIR = "data"

AUTHOR = "A I Sufian Murad Protik"
COURSE = "DS 201, Principles of Data Science, Fall 2026, Lafayette College"

# blue for the main thing in a chart, grays for the rest
BLUE = "#2E5EAA"
ORANGE = "#C8553D"
GRAY = "#9AA3AE"
DARK_GRAY = "#5A6470"
LIGHT = "#DDE3EA"


@st.cache_data(show_spinner="Loading data...")
def load_data():
    """All 24,822 programs, plus the reporting rate table for the missing data chart."""
    programs = analysis.load_programs(DATA_DIR + "/programs.csv")
    reporting = pd.read_csv(DATA_DIR + "/reporting_rate_by_size.csv")
    return programs, reporting


@st.cache_data(show_spinner="Fitting the models (takes about 20 seconds the first time)...")
def load_results():
    """Run all the models one time and keep the results so every page can use them."""
    programs, _ = load_data()
    rows = analysis.model_rows(programs)
    mann_whitney, ols = analysis.public_vs_private(rows)
    classification = analysis.classify_high_earners(rows)
    seven, n_seven = analysis.four_vs_seven_years(rows)
    return {
        "n_rows": len(rows),
        "n_institutions": rows["OPEID6"].nunique(),
        "three_models": analysis.compare_three_models(rows),
        "fields": analysis.compare_within_fields(rows),
        "mann_whitney": mann_whitney,
        "ols": ols,
        "classification": classification,
        "seven_years": seven,
        "n_seven": n_seven,
    }


def main_split_r2():
    """R^2 and RMSE of the three models on the main split (seed 201)."""
    results = load_results()["three_models"]
    main = results[results["seed"] == analysis.MAIN_SEED].set_index("model")
    return main["r2"], main["rmse"]


def money(value):
    """Show a number as dollars. Rounds .5 up so $59,186.50 shows as $59,187."""
    return "$" + format(int(value + 0.5), ",")


def style(fig, height=420, legend=False):
    """Same look for every plotly chart."""
    fig.update_layout(template="simple_white", font=dict(size=15), height=height,
                      margin=dict(l=10, r=20, t=30, b=10), showlegend=legend)
    return fig
