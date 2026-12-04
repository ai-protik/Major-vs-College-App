"""Explore page: pick a major and see what it earns at every college."""
import plotly.express as px
import streamlit as st

from utils.shared import BLUE, DARK_GRAY, GRAY, LIGHT, ORANGE, load_data, money, style



def render():
    programs, _ = load_data()

    st.title("Explore a major")
    st.markdown("Pick a major to see what its graduates earn at every college that reports it. You can "
                "highlight up to three colleges to compare them.")

    # only show families that have at least 30 programs
    family_counts = programs["FAMILY"].value_counts()
    families = sorted(family_counts[family_counts >= 30].index)
    col1,col2 = st.columns(2)
    family = col1.selectbox("Major family", families, index=families.index("Computer Science"))
    majors = programs.loc[programs["FAMILY"] == family, "MAJOR"].value_counts()
    major_list = list(majors.index)
    if "Computer Science" in major_list:
        start = major_list.index("Computer Science")
    else:
        start = 0
    major = col2.selectbox("Major", major_list, index=start)
    st.caption(f"{majors[major]} programs have this major.")

    chosen = programs[programs["MAJOR"] == major].copy()
    college_names = sorted(chosen["INSTNM"].unique())
    default = []
    if "Lafayette College" in college_names:
        default = ["Lafayette College"]
    highlight = st.multiselect("Highlight colleges (up to 3)", college_names, default=default, max_selections=3)

    # one dot per college, with the national 25th to 75th percentile shaded behind
    chosen["Group"] = "Other colleges"
    chosen.loc[chosen["INSTNM"].isin(highlight), "Group"] = "Highlighted"
    p25 = chosen["EARN_P25_4YR_NAT"].iloc[0]
    p75 = chosen["EARN_P75_4YR_NAT"].iloc[0]

    fig = px.strip(chosen, x="EARN_MDN_4YR", color="Group", hover_name="INSTNM",
                   hover_data={"EARN_COUNT_WNE_4YR": True, "Group": False},
                   color_discrete_map={"Other colleges": GRAY, "Highlighted": ORANGE},
                   labels={"EARN_MDN_4YR": "Median earnings 4 years after completion",
                           "EARN_COUNT_WNE_4YR": "Graduates"})
    fig.add_vrect(x0=p25, x1=p75, fillcolor=LIGHT, opacity=0.6, line_width=0)
    fig.add_annotation(x=(p25 + p75) / 2, y=1.05, yref="paper", showarrow=False,
                       font=dict(size=13, color=DARK_GRAY), text="national 25th to 75th percentile")
    fig.update_traces(marker=dict(size=9))
    fig.update_xaxes(tickprefix="$", tickformat=",")
    fig.update_yaxes(visible=False)
    st.plotly_chart(style(fig, 340), use_container_width=True)
    st.caption(f"Each dot is one college's {major} program ({len(chosen)} programs). "
               f"Median across them: {money(chosen['EARN_MDN_4YR'].median())}. Hover over a dot for the "
               "college and the number of graduates.")

    # numbers for the highlighted colleges next to each other
    picked = chosen[chosen["INSTNM"].isin(highlight)].sort_values("EARN_MDN_4YR", ascending=False)
    if len(picked) > 0:
        cols = st.columns(len(picked))
        i = 0
        for _, row in picked.iterrows():
            cols[i].metric(row["INSTNM"], money(row["EARN_MDN_4YR"]))
            if row["EARN_COUNT_WNE_4YR"] > 0:
                cols[i].caption(f"{row['CONTROL']} · based on {row['EARN_COUNT_WNE_4YR']:.0f} graduates")
            else:
                cols[i].caption(row["CONTROL"])
            i += 1

    # every major family at once
    st.subheader("Earnings by major family")
    summary = programs.groupby("FAMILY")["EARN_MDN_4YR"].agg(["median", "size"])
    order = list(summary[summary["size"] >= 300].sort_values("median").index)
    big_families = programs[programs["FAMILY"].isin(order)]
    fig = px.box(big_families, x="EARN_MDN_4YR", y="FAMILY", points=False,
                 category_orders={"FAMILY": order[::-1]}, color_discrete_sequence=[BLUE])
    fig.update_xaxes(title="Median earnings 4 years after completion", tickprefix="$", tickformat=",")
    fig.update_yaxes(title=None)
    st.plotly_chart(style(fig, 640), use_container_width=True)
    st.caption("Major families with at least 300 programs, sorted by median. Each box shows the spread "
               "across colleges.")
