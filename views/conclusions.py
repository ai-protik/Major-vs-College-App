"""Conclusions page: key insights, limitations, and references."""
import streamlit as st

import analysis
from utils.shared import load_results, main_split_r2


def render():
    # pull out the numbers the text needs so they always match the other pages
    results = load_results()
    r2, _ = main_split_r2()
    fields = results["fields"].set_index("field")["gain"]
    # row 2 is the model with major family and college traits as controls
    with_traits = results["ols"]["pct_difference"][2]
    seven = analysis.summarize(results["seven_years"]).pivot(index="model", columns="outcome", values="mean")

    st.title("Conclusions")

    # main findings, written as short paragraphs
    st.header("Key insights")
    st.markdown(
        f"Major matters more than college. On colleges the models never saw, major family alone explains "
        f"about {r2['Major only']:.0%} of the variation in early career earnings, college traits alone about "
        f"{r2['College only']:.0%}, and both about {r2['Both']:.0%}.\n\n"
        f"How much the college adds depends on the field though. College traits add about "
        f"{fields['Computer Science'] * 100:.0f} points in computer science and "
        f"{fields['Business'] * 100:.0f} in business, compared with {fields['Engineering'] * 100:.0f} in "
        f"engineering and {fields['Visual and Performing Arts'] * 100:.0f} in visual and performing arts.\n\n"
        f"Private nonprofit programs earn more on average, but about {abs(with_traits):.0f}% less than "
        "public programs at colleges with similar traits. Out of the "
        "college traits, graduation rate is the one that stands out, in the regression and in the "
        "decision tree. And the pattern still holds seven years out, even though the college's share "
        f"grows a little (college only R² {seven.loc['College only', '4 years']:.0%} at 4 years vs. "
        f"{seven.loc['College only', '7 years']:.0%} at 7 years)."
    )

    st.header("What this means for students")
    st.markdown(
        "For most students, what they study tells you more about their early earnings than which college "
        "they go to. This is especially true in fields like engineering, where programs pay about the same "
        "almost anywhere. In computer science and business the college seems to matter more, so in those "
        "fields it makes sense to compare the specific programs. None of this proves cause and effect."
    )

    # limitations that apply to every result
    st.header("Limitations")
    st.markdown(
        "* Only bachelor's programs that report earnings (38% of them), so small programs are mostly hidden.\n"
        "* Only graduates who got federal aid and were working and not in school.\n"
        "* Students choose their colleges and majors, so the results can't show cause and effect.\n"
        "* The college traits are measured now, but the earnings come from earlier graduating classes."
    )

    st.header("References")
    st.markdown(
        "* Dale, S. B., & Krueger, A. B. (2002). Estimating the payoff to attending a more selective college: "
        "An application of selection on observables and unobservables. *The Quarterly Journal of Economics, "
        "117*(4), 1491 to 1527.\n"
        "* Eide, E. R., Hilmer, M. J., & Showalter, M. H. (2016). Is it where you go or what you study? The "
        "relative influence of college selectivity and college major on earnings. *Contemporary Economic "
        "Policy, 34*(1), 37 to 46.\n"
        "* U.S. Department of Education. (2026). *College Scorecard data* [Data set]. "
        "https://collegescorecard.ed.gov/data/"
    )
