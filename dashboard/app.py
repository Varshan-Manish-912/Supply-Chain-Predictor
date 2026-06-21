from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
print(sys.path)
import streamlit as st

from views.home import show_home
from views.prediction import show_prediction
from views.graphs import show_graph
from views.analytics import show_analytics


st.set_page_config(
    page_title="Supply Chain Risk Predictor",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(

    "",

    [

        "Home",

        "Prediction",

        "Knowledge Graph",

        "Analytics"

    ]

)

if page == "Home":

    show_home()

elif page == "Prediction":

    show_prediction()

elif page == "Knowledge Graph":

    show_graph()

else:

    show_analytics()