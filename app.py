import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Shopping Assistant", layout="wide")

st.title("🛒 AI Shopping Assistant")

view = st.sidebar.radio("Select Mode", ["User", "Owner"])

data = pd.DataFrame({
    "product_id": [1,2,3,4,5],
    "name": ["Earbuds","Shoes","Watch","T-shirt","Coffee Maker"],
    "category": ["Electronics","Fashion","Electronics","Fashion","Home"],
    "price": [2999,2499,4999,799,3499],
    "rating": [4.5,4.2,4.6,4.0,4.3]
})

if view == "User":
    st.header("👤 User View")

    budget = st.slider("Budget", 500, 10000, 3000)
    category = st.selectbox("Category", data["category"].unique())

    filtered = data[(data["price"] <= budget) & (data["category"] == category)]

    st.subheader("🎯 Top Picks")
    st.dataframe(filtered)

else:
    st.header("🧑‍💼 Owner Dashboard")

    st.subheader("📊 Category Distribution")
    st.bar_chart(data["category"].value_counts())
