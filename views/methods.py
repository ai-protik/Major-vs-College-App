"""Approach page: a plain summary of how I did the analysis."""
import streamlit as st

from utils.shared import load_results


def render():
    results = load_results()

    st.title("Approach")
    st.markdown(
        "The main question is a comparison. **How well can you predict a program's earnings if you only "
        "know its major, compared with if you only know things about its college?**"
    )

    # the three models side by side
    col1, col2, col3 = st.columns(3)
    col1.markdown("#### Model 1\n**Major family only**\n\nWhich major family the program is in.")
    col2.markdown("#### Model 2\n**College traits only**\n\nAdmission rate, cost of attendance, graduation "
                  "rate, retention rate, share of students with Pell grants, undergraduate enrollment (log), "
                  "share of undergrads who are women, and public or private.")
    col3.markdown("#### Model 3\n**Both**\n\nIf this one is barely better than Model 1, then the college "
                  "doesn't add much once you know the major.")

    # how the comparison is kept fair (same rows, split by college, 5 splits)
    st.markdown("### Keeping the comparison fair")
    st.markdown(
        f"All of the models use the same {results['n_rows']:,} programs at "
        f"{results['n_institutions']:,} institutions, the ones that have every college trait. The 80/20 "
        "train/test split is done by institution, so all of a college's programs (and its branch "
        "campuses) are on the same side, and the score shows how well a model predicts earnings at new "
        "colleges.\n\n"
        "I score the models with held out R², which is the share of the variation in log earnings the "
        "model explains on the test colleges, and I also report RMSE in dollars. Each comparison is "
        "repeated with five different random splits to see how much the numbers move around."
    )

    # the other analyses that come after the main one
    st.markdown("### Follow up analyses")
    st.markdown(
        "* Inside engineering, business, computer science, visual and performing arts, English, history, "
        "foreign languages, and psychology, I compare the detailed major alone with the detailed major "
        "plus college traits.\n"
        "* For public vs. private, a Mann Whitney U test inside computer science, then OLS regressions "
        "where I add major family and college traits as controls.\n"
        "* Logistic regression and a decision tree that predict whether a program earns above the median.\n"
        "* The main comparison again, but with earnings 7 years after finishing."
    )
    # answer to Prof. Yun's question about doing it at the college level
    st.markdown("### Why the unit is the program")
    st.markdown(
        "Every model treats one program (one major at one college) as one data point. If I averaged up "
        "to whole colleges, all of a college's majors would get mixed together and the major side of the "
        "comparison would disappear, and that comparison is the point of the project."
    )
    st.caption("Tools: pandas, SQLite, scikit learn, statsmodels, SciPy, Plotly, Streamlit. "
               "Earnings are modeled on the log scale because a few programs earn way more than the rest.")
