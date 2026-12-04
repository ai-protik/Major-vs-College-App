"""Result: how much the college traits add inside each field."""
import plotly.graph_objects as go
import streamlit as st

from utils.shared import BLUE, DARK_GRAY, GRAY, load_results, style


def render():
    # one row per field, sorted so the biggest gain ends up at the top of the chart
    fields = load_results()["fields"].sort_values("gain")

    st.title("Does it depend on the field?")
    st.markdown("Inside each field I compare a model that only has the detailed major with one that also "
                "has the college traits. Each bar is the extra share of variation the college traits "
                "explain on unseen colleges.")

    # blue for the fields above the median gain, gray for the rest
    colors = []
    labels = []
    for g in fields["gain"]:
        if g >= fields["gain"].median():
            colors.append(BLUE)
        else:
            colors.append(GRAY)
        labels.append(f"+{g * 100:.0f} pts")

    # horizontal bars with lines for the lowest and highest gain over 5 splits
    fig = go.Figure(go.Bar(
        x=fields["gain"], y=fields["field"], orientation="h", marker_color=colors,
        text=labels, textposition="inside", insidetextanchor="start", textfont=dict(color="white", size=16),
        error_x=dict(type="data", symmetric=False, array=fields["gain_max"] - fields["gain"],
                     arrayminus=fields["gain"] - fields["gain_min"], color=DARK_GRAY, thickness=1.5)))
    fig.update_xaxes(title="Extra held out R² from adding college traits", tickformat=".0%", range=[0, 0.7])
    fig.update_yaxes(title=None)
    st.plotly_chart(style(fig, 500), use_container_width=True)
    st.caption("Average over five splits by institution. The lines show the lowest and highest.")

    st.markdown(
        "Inside computer science and business, knowing the college helps the predictions a lot more than "
        "inside engineering or visual and performing arts, so where you go seems to matter more for some "
        "majors. That lines up with Eide et al. (2016), who found the payoff of a selective college was "
        "biggest for business majors."
    )
    # caveat for fields where almost every program has the same CIP code
    st.markdown("English, history, and psychology need a caveat. Almost every program in those fields uses the "
                "same one or two CIP codes (history has only one), so the detailed major can't explain anything "
                "there and the college traits end up doing all the work. Foreign languages is a fairer humanities "
                "comparison because it has nine detailed majors, and there the college adds about as much as it "
                "does in engineering.")
    st.caption("I also tried philosophy and religion, but it only has 116 programs and the results jumped "
               "around too much between splits to say anything, so I left it out.")

    # full table for anyone who wants the exact numbers
    with st.expander("See the numbers"):
        table = fields[["field", "programs", "colleges", "r2_major_only", "r2_with_college", "gain"]].copy()
        table.columns = ["Field", "Programs", "Colleges", "R² detailed major", "R² plus college", "Gain"]
        table = table.sort_values("Gain", ascending=False).round(2)
        st.dataframe(table, hide_index=True, use_container_width=True)
