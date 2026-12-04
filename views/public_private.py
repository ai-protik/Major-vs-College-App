"""Result: public vs. private nonprofit (Mann Whitney test and OLS with controls)."""
import plotly.graph_objects as go
import streamlit as st

from utils.shared import BLUE, DARK_GRAY, GRAY, load_results, money, style


def render():
    results = load_results()
    # Mann Whitney result for computer science and the OLS table
    test = results["mann_whitney"]
    ols = results["ols"]

    st.title("Public vs. private nonprofit colleges")

    col1, col2 = st.columns([2, 3])
    # left: one major (computer science) compared with the Mann Whitney test
    with col1:
        st.markdown(f"#### One major: {test['major']}")
        st.metric("Median program, private nonprofit", money(test["median_private"]))
        st.caption(f"{test['n_private']} programs")
        st.metric("Median program, public", money(test["median_public"]))
        st.caption(f"{test['n_public']} programs")
        st.markdown(f"Mann Whitney U test: p = {test['p_value']:.4f}. I used this test instead of a t test "
                    "because earnings are skewed and it does not assume a normal distribution.")
    # right: OLS estimates as dots with 95% confidence intervals
    with col2:
        labels = ["No controls", "+ major family", "+ major family<br>+ college traits"]
        fig = go.Figure(go.Scatter(
            x=ols["pct_difference"], y=labels, mode="markers",
            marker=dict(size=14, color=[GRAY, GRAY, BLUE]),
            error_x=dict(type="data", symmetric=False, array=ols["ci_high"] - ols["pct_difference"],
                         arrayminus=ols["pct_difference"] - ols["ci_low"], color=DARK_GRAY, thickness=2)))
        fig.add_vline(x=0, line_dash="dot", line_color=DARK_GRAY)
        fig.update_xaxes(title="Private nonprofit vs. public earnings (%)", ticksuffix="%")
        fig.update_yaxes(title=None, autorange="reversed")
        st.plotly_chart(style(fig, 330), use_container_width=True)
        st.caption("OLS regressions on all majors with 95% confidence intervals. The standard errors are "
                   "clustered by college, since programs at the same college are related.")

    # percent differences from the 3 OLS models (no controls, + major, + traits)
    no_controls = ols["pct_difference"][0]
    with_major = ols["pct_difference"][1]
    with_traits = ols["pct_difference"][2]
    st.markdown(
        f"Across all majors, private nonprofit programs earn about {no_controls:.0f}% more, and about "
        f"{with_major:.0f}% more when comparing the same major family. But when I compare colleges with "
        f"similar admission rates, cost, graduation and retention rates and so on, private programs earn "
        f"about {abs(with_traits):.0f}% less. So the private advantage seems to come from what private "
        "colleges are like (selective, expensive, high graduation rates)."
    )
