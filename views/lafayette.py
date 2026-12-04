"""Case study: Lafayette College's programs compared with the national medians."""
import plotly.graph_objects as go
import streamlit as st

from utils.shared import DARK_GRAY, LIGHT, ORANGE, load_data, style


def render():
    programs, _ = load_data()
    # only Lafayette's programs, sorted by earnings
    lafayette = programs[programs["INSTNM"] == "Lafayette College"].sort_values("EARN_MDN_4YR")

    st.title("Lafayette case study")

    fig = go.Figure()
    # gray line from the national median to Lafayette's median for each major
    for _, row in lafayette.iterrows():
        fig.add_trace(go.Scatter(x=[row["EARN_MDN_4YR_NAT"], row["EARN_MDN_4YR"]], y=[row["MAJOR"], row["MAJOR"]],
                                 mode="lines", line=dict(color=LIGHT, width=6), hoverinfo="skip",
                                 showlegend=False))
    # white dots for the national median, orange dots for Lafayette
    fig.add_trace(go.Scatter(x=lafayette["EARN_MDN_4YR_NAT"], y=lafayette["MAJOR"], mode="markers",
                             name="National median",
                             marker=dict(color="white", size=13, line=dict(color=DARK_GRAY, width=2)),
                             hovertemplate="National median: $%{x:,.0f}<extra></extra>"))
    fig.add_trace(go.Scatter(x=lafayette["EARN_MDN_4YR"], y=lafayette["MAJOR"], mode="markers+text",
                             name="Lafayette", marker=dict(color=ORANGE, size=13),
                             text=["  n=" + str(int(n)) for n in lafayette["EARN_COUNT_WNE_4YR"]],
                             textposition="middle right",
                             hovertemplate="Lafayette: $%{x:,.0f}<extra></extra>"))
    # leave some room on both sides of the x axis for the labels
    low = min(lafayette["EARN_MDN_4YR_NAT"].min(), lafayette["EARN_MDN_4YR"].min())
    high = max(lafayette["EARN_MDN_4YR_NAT"].max(), lafayette["EARN_MDN_4YR"].max())
    fig.update_xaxes(title="Median earnings 4 years after completion", tickprefix="$", tickformat=",",
                     range=[low - 5000, high + 12000])
    fig.update_yaxes(title=None)
    fig=style(fig, 460, legend=True)
    fig.update_layout(legend=dict(orientation="h", y=1.08, x=0))
    st.plotly_chart(fig, use_container_width=True)
    st.caption("n is the number of Lafayette graduates behind each median.")

    # how many graduates each Lafayette median is based on
    counts = lafayette["EARN_COUNT_WNE_4YR"]
    st.markdown(
        f"All {len(lafayette)} Lafayette programs that report earnings are above the national median for "
        f"their major. But each one is based on only {counts.min():.0f} to {counts.max():.0f} graduates, and "
        "Lafayette is selective and expensive, which the public vs. private results suggest explains a lot, "
        "so I can't say Lafayette itself is the reason."
    )
