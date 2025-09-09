import streamlit as st
import pandas as pd

st.title("🏠 Homepage - Trending Products & Complaints")

# Dummy data
data = {
    "Product": ["Milk", "Chips", "Juice", "Bread"],
    "Complaints": [12, 7, 15, 9],
    "Trust Score": [78, 65, 50, 82]
}
df = pd.DataFrame(data)

st.subheader("🔥 Trending Products with Complaints")
st.dataframe(df)

st.bar_chart(df.set_index("Product")["Complaints"])
