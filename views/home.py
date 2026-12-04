"""Overview page: title, my name, the question, and the short answer."""
import streamlit as st

from utils.shared import AUTHOR, COURSE, load_data, main_split_r2, money


def render():
    programs, _ = load_data()
    r2, _ =main_split_r2()

    # title, my name, and the bachelor's only note (Prof. Yun asked for this)
    st.title("Does your major matter more than your college?")
    st.markdown("#### Early career earnings across U.S. bachelor's programs")
    st.markdown(f"**{AUTHOR}** · {COURSE}")
    st.info("This project only looks at **bachelor's** programs. Associate's, master's, "
            "and doctoral programs are not included.")

    # problem statement
    st.markdown("### The question")
    st.markdown(
        "How much of the difference in what graduates earn four years after college goes with "
        "**their major**, and how much goes with **the college they went to**? For the college I use "
        "things like admission rate, cost, graduation and retention rates, Pell share, size, and "
        "whether it is public or private."
    )

    st.markdown("### Why it matters")
    st.markdown(
        "Picking a college is one of the biggest money decisions a family makes, and most of the "
        "attention goes to the name of the school. If the major explains more of the difference in "
        "earnings than the college does, then students should probably be getting different advice, "
        "especially when one school costs a lot more than the other."
    )

    # quick numbers about the cleaned data
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Programs analyzed", f"{len(programs):,}")
    col2.metric("Institutions", f"{programs['OPEID6'].nunique():,}")
    col3.metric("Detailed majors", f"{programs['CIPCODE'].nunique():,}")
    col4.metric("Median earnings, 4 years out", money(programs["EARN_MDN_4YR"].median()))

    # short version of the result, the numbers come from the main split
    st.markdown("### The short answer")
    st.markdown(
        f"On colleges the models never saw, **major alone explains about {r2['Major only']:.0%}** of the "
        f"variation in program earnings, **college traits alone explain about {r2['College only']:.0%}**, "
        f"and both together about {r2['Both']:.0%}. So major matters a lot more. How much the college adds "
        "depends on the field though, and private nonprofit programs earn a bit less than public ones at "
        "similar colleges."
    )
    st.caption("None of this shows cause and effect. Students choose their majors and "
               "colleges, so a college with high earning graduates might just be admitting students who "
               "would earn a lot anyway. The pages in the sidebar go in order.")
