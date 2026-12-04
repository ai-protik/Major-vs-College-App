"""Result: does the main comparison change 7 years after finishing?"""
import plotly.graph_objects as go
import streamlit as st

import analysis
from utils.shared import BLUE, ORANGE, load_results, style


def render():
    results = load_results()
    # average R^2 over 5 splits for each model and outcome
    summary = analysis.summarize(results["seven_years"]).pivot(index="model", columns="outcome", values="mean")
    summary = summary.loc[analysis.MODEL_NAMES]


    st.title("4 vs. 7 years after graduation")
    st.markdown(f"Here the main comparison is done again on the {results['n_seven']:,} programs that report "
                "both 4 year and 7 year earnings, so both outcomes use the same programs.")

    # grouped bars: 4 years in blue, 7 years in orange
    fig = go.Figure()
    fig.add_trace(go.Bar(name="4 years", x=summary.index, y=summary["4 years"], marker_color=BLUE,
                         text=[f"{v:.0%}" for v in summary["4 years"]], textposition="outside"))
    fig.add_trace(go.Bar(name="7 years", x=summary.index, y=summary["7 years"], marker_color=ORANGE,
                         text=[f"{v:.0%}" for v in summary["7 years"]], textposition="outside"))
    fig.update_layout(barmode="group")
    fig.update_yaxes(title="Held out R² (average of five splits)", tickformat=".0%", range=[0, 0.8])
    st.plotly_chart(style(fig, 420, legend=True), use_container_width=True)

    # compare how each model changes from 4 to 7 years
    st.markdown(
        f"Major still explains a lot more than college traits seven years out. The major only model goes "
        f"down a little ({summary.loc['Major only', '4 years']:.0%} to {summary.loc['Major only', '7 years']:.0%}) "
        f"and the college only model goes up a little ({summary.loc['College only', '4 years']:.0%} to "
        f"{summary.loc['College only', '7 years']:.0%}). So the college seems to matter slightly more as "
        "careers go on."
    )
