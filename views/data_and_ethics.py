"""Data page: what the data looks like, its limitations, and ethical considerations."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from utils.shared import BLUE, load_data, style


def render():
    programs, reporting = load_data()

    st.title("Data, limitations, and ethics")

    # key characteristics
    st.header("Key characteristics")
    st.markdown(
        "All the data is from the U.S. Department of Education's **College Scorecard** (October 15, 2026 "
        "release). The earnings come from matching federal financial aid records to IRS tax records."
    )
    col1, col2 = st.columns(2)
    col1.markdown("**Field of Study file** "
                  "([download](https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Field-of-Study_10152026.zip))  \n"
                  "223,587 rows, one for each college, major, and degree level, with median earnings 1, 4, 5, "
                  "and 7 years after finishing.")
    col2.markdown("**Institution file** "
                  "([download](https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Institution_10152026.zip))  \n"
                  "6,278 colleges, with admission rate, cost, graduation and retention rates, Pell share, "
                  "enrollment, share of women, and public or private.")

    st.markdown(
        "Each row in my analysis is one program, meaning one major (a 4 digit CIP code) at one institution. "
        "The outcome is median earnings 4 years after finishing the degree, for graduates who got federal "
        "aid and were working and not in school that year. I group majors into families using the first "
        "two digits of the CIP code, so 11 is computer science, 14 is engineering, and so on."
    )

    st.subheader("From the raw files to the analysis table")
    pipeline = pd.DataFrame({
        "Step": ["Field of Study file, all degree levels", "Bachelor's degrees only",
                 "With 4 year earnings reported", "One row per main campus and major",
                 "With every college trait (used in models)"],
        "Programs": ["223,587", "70,944", "27,063", "24,822", "23,060"],
        "Note": ["", "", "43,881 missing: 42,955 privacy suppressed, 926 blank",
                 "Branch campuses repeat the main campus's earnings, so 2,241 copies were removed",
                 "1,385 institutions"],
    })
    st.dataframe(pipeline, hide_index=True, use_container_width=True)
    st.caption("Source links: [data page](https://collegescorecard.ed.gov/data/) · "
               "[data dictionary](https://collegescorecard.ed.gov/data/data-documentation/) · "
               "[Field of Study documentation](https://collegescorecard.ed.gov/files/FieldOfStudyDataDocumentation.pdf)")

    # limitations
    st.header("Limitations")
    col1, col2 = st.columns([3, 2])
    with col1:
        labels = []
        for v in reporting["pct_reported"]:
            labels.append(str(round(v)) + "%")
        fig = go.Figure(go.Bar(x=reporting["size"], y=reporting["pct_reported"], marker_color=BLUE,
                               text=labels, textposition="outside"))
        fig.update_yaxes(title="Programs with earnings reported", ticksuffix="%", range=[0, 105])
        fig.update_xaxes(title="Degrees awarded by the program")
        st.plotly_chart(style(fig, 380), use_container_width=True)
    with col2:
        st.markdown(
            "* 61.9% of bachelor's programs have no earnings, mostly because they are too small to "
            "publish, so small programs are mostly hidden.\n"
            "* Only graduates with federal aid count. Students who paid without aid are left out, and "
            "there are probably more of them at expensive, selective colleges.\n"
            "* If someone was in medical school or a PhD program during the measurement year, they are "
            "not counted at all.\n"
            "* Students choose their colleges and majors, so none of this is causal."
        )
    n_high = programs["EARN_COUNT_HIGH_CRED_4YR"].notna().sum()
    st.markdown(
        "Because of these gaps, every result in this app only describes the programs that report earnings. "
        "There is a column for how many graduates went on to a higher "
        f"degree, which could show the grad school problem, but it is only reported for {n_high:,} of "
        f"{len(programs):,} programs, which is too few to adjust for, so I only use it to describe the problem."
    )

    # ethics
    st.header("Ethical considerations")
    st.markdown(
        "Students did not each agree to have their aid records linked to their tax records. Federal law "
        "allows it, and the government only publishes medians and hides small programs to protect "
        "privacy. I only use the published numbers and never try to estimate the suppressed ones."
    )
    st.markdown(
        "There is also the question of who is represented. The data leans toward big programs at big "
        "colleges and leaves out students who paid without aid, so the results might be less accurate "
        "for small colleges, rare majors, and the selective schools people argue about the most."
    )
    st.markdown(
        "The results could also be misused. Ranking majors and colleges by salary could push students away "
        "from lower paid fields that communities need, like education and social work, and it treats "
        "salary like it is the only value of a degree. For that reason this app has no overall ranking. "
        "It shows how many graduates each number is based on, and it shows national ranges instead of "
        "single numbers where it can."
    )
