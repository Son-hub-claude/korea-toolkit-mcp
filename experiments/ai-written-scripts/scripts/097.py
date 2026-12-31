# packages: streamlit pandas numpy
# task: Streamlit dashboard
from streamlit.testing.v1 import AppTest


def dashboard():
    import numpy as np
    import pandas as pd
    import streamlit as st

    st.set_page_config(page_title="Sales", layout="wide")
    st.title("Sales dashboard")

    @st.cache_data
    def load():
        rng = np.random.default_rng(0)
        return pd.DataFrame({"region": rng.choice(["north", "south"], 100),
                             "sales": rng.integers(10, 100, 100)})

    df = load()
    region = st.sidebar.selectbox("Region", ["all", "north", "south"])
    minimum = st.sidebar.slider("Minimum sale", 0, 100, 20)
    view = df[df["sales"] >= minimum]
    if region != "all":
        view = view[view["region"] == region]

    left, right = st.columns(2)
    left.metric("Orders", len(view))
    right.metric("Total", int(view["sales"].sum()))
    st.bar_chart(view.groupby("region")["sales"].sum())
    st.dataframe(view)


at = AppTest.from_function(dashboard)
at.run(timeout=30)
print([m.value for m in at.metric])
at.sidebar.selectbox[0].select("north").run()
at.sidebar.slider[0].set_value(50).run()
print([m.value for m in at.metric])
print("exceptions:", len(at.exception))
