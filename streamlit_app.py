"""Does Your Major Matter More Than Your College?

Main file for my Streamlit app. To run it:
    streamlit run streamlit_app.py

Each page is its own file in views/ and has a render() function.
All the numbers come from analysis.py.
"""
import streamlit as st

from utils.shared import AUTHOR, COURSE, load_data, load_results
from views import (classification, conclusions, data_and_ethics, explore, fields, home,
                   lafayette, major_vs_college, methods, public_private, seven_years)

st.set_page_config(page_title="Major vs. College", layout="wide")

# page name in the sidebar -> the file that draws it
PAGES = {
    "Overview": home,
    "Data, limitations, and ethics": data_and_ethics,
    "Explore a major": explore,
    "Approach": methods,
    "Major vs. college": major_vs_college,
    "Does it depend on the field?": fields,
    "Public vs. private": public_private,
    "Predicting high earners": classification,
    "4 vs. 7 years out": seven_years,
    "Lafayette case study": lafayette,
    "Conclusions": conclusions,
}

st.sidebar.title("Major vs. College")
st.sidebar.caption(AUTHOR + "  \n" + COURSE)
choice = st.sidebar.radio("Go to", list(PAGES.keys()))
st.sidebar.caption("Bachelor's programs only. Data: College Scorecard, October 15, 2026 release.")

# load the data and run the models once before drawing the page
load_data()
load_results()

PAGES[choice].render( )
