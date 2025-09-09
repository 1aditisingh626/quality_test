import streamlit as st
import pandas as pd

st.title("🏭 Vendor Dashboard")

# Dummy vendor data
vendor_data = {
    "Product": ["Milk", "Chips", "Juice"],
    "Complaints": [12, 7, 15],
    "Resolved": [10, 3, 7],
}
df = pd.DataFrame(vendor_data)
df["Trust Score"] = (df["Resolved"] / df["Complaints"]) * 100

st.subheader("📊 Vendor Performance")
st.dataframe(df)

st.bar_chart(df.set_index("Product")["Trust Score"])
