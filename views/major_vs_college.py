"""Main result: held out R^2 for major only, college only, and both."""
import plotly.graph_objects as go
import streamlit as st

import analysis
from utils.shared import BLUE, DARK_GRAY, GRAY, load_results, main_split_r2, money, style


def render():
    results = load_results()
    r2, rmse = main_split_r2()
    # lowest and highest R^2 across the 5 splits, for the error bars
    ranges = analysis.summarize(results["three_models"]).set_index("model").loc[analysis.MODEL_NAMES]
    values = r2.loc[analysis.MODEL_NAMES]
    # how much each side adds on top of the other, in R^2 points
    college_adds = (values["Both"] - values["Major only"]) * 100
    major_adds = (values["Both"] - values["College only"]) * 100

    st.title("Major vs. college")

    col1, col2 = st.columns([3, 2])
    # bar chart of the three models
    with col1:
        bar_labels = [f"{v:.0%}" for v in values]
        fig = go.Figure(go.Bar(
            x=values.index, y=values.values, marker_color=[BLUE, GRAY, DARK_GRAY],
            text=bar_labels, textposition="inside", insidetextanchor="middle",
            textfont=dict(color="white", size=22),
            error_y=dict(type="data", symmetric=False, array=(ranges["high"] - values).values,
                         arrayminus=(values - ranges["low"]).values, color=DARK_GRAY, thickness=1.5)))
        fig.update_yaxes(title="Held out R² (share of variation explained)", tickformat=".0%", range=[0, 0.75])
        fig.update_xaxes(title=None)
        st.plotly_chart(style(fig, 440), use_container_width=True)
        st.caption("Bars are the main 80/20 split. The lines go from the lowest to the highest R² across "
                   "five splits by institution.")
    # the same comparison as numbers
    with col2:
        st.metric("College traits add on top of major", f"+{college_adds:.0f} points")
        st.metric("Major adds on top of college traits", f"+{major_adds:.0f} points")
        st.metric("Typical prediction error, both", money(rmse["Both"]))
        st.caption("Typical error is the RMSE in dollars on the test colleges.")

    st.markdown(
        f"If you only know a program's major family, you can explain about {values['Major only']:.0%} of "
        f"the variation in earnings at colleges the model never saw. If you only know the college's traits, "
        f"it is about {values['College only']:.0%}. Adding the college to the major does help, by about "
        f"{college_adds:.0f} points, but the major is doing most of the work."
    )
    # link to the earlier research
    st.markdown(
        "This fits with earlier research. Dale and Krueger (2002) compared students who were admitted to "
        "similar colleges and found that going to the more selective one made little difference in "
        "earnings for most students. That suggests part of the link between college and earnings comes "
        "from who enrolls there."
    )
