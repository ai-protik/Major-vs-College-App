"""Result: classifying programs as above or below the median earnings."""
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from utils.shared import BLUE, GRAY, load_results, money, style


def render():
    # get the classification results (already computed in shared.py)
    results = load_results()
    clf = results["classification"]

    st.title("Predicting high earners")

    # accuracy of both models next to the guessing baseline
    col1, col2, col3 = st.columns(3)
    col1.metric("Logistic regression accuracy", f"{clf['logistic_accuracy']:.0%}")
    col2.metric("Decision tree accuracy", f"{clf['tree_accuracy']:.0%}")
    col3.metric("Guessing the bigger group", f"{clf['baseline_accuracy']:.0%}")
    st.caption(f"Above or below {money(clf['median'])}, which is the median of the {results['n_rows']:,} "
               "programs used in the models. Tested on colleges the models never saw.")

    col1, col2 = st.columns(2)
    # left: confusion matrix for logistic regression, right: what the tree relies on
    with col1:
        fig = px.imshow(clf["logistic_confusion"], text_auto=",", color_continuous_scale=["#FFFFFF", BLUE],
                        x=["Predicted below", "Predicted above"], y=["Actually below", "Actually above"])
        fig.update_coloraxes(showscale=False)
        st.plotly_chart(style(fig, 360), use_container_width=True)
        st.caption("Confusion matrix for logistic regression.")
    with col2:
        importance = clf["tree_importance"].sort_values()
        importance = importance[importance >= 0.005] #hide the ones that are basically 0
        colors = []
        for name in importance.index:
            if "Major" in name:
                colors.append(BLUE)
            else:
                colors.append(GRAY)
        fig = go.Figure(go.Bar(x=importance.values, y=importance.index, orientation="h", marker_color=colors,
                               text=[f"{v:.2f}" for v in importance.values], textposition="outside"))
        fig.update_xaxes(title="Feature importance in the decision tree (adds to 1)", range=[0, 1])
        fig.update_yaxes(title=None)
        st.plotly_chart(style(fig, 360), use_container_width=True)
        st.caption("Traits with importance under 0.005 are not shown.")

    # what the classification part shows
    st.markdown("The major family does most of the work in sorting high and low earning programs, and "
                "graduation rate is the college trait that matters the most. This matches what the "
                "regression models showed.")
