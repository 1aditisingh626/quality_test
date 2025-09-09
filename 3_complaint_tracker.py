import streamlit as st
import pandas as pd

st.title("📌 Complaint Tracker")

# Dummy complaint data
complaints = {
    "Complaint ID": [101, 102, 103],
    "Product": ["Milk", "Chips", "Juice"],
    "Status": ["Resolved", "Pending", "In Progress"]
}
df = pd.DataFrame(complaints)

st.dataframe(df)
selected = st.selectbox("Check status of complaint ID:", df["Complaint ID"])
status = df[df["Complaint ID"] == selected]["Status"].values[0]
st.info(f"Complaint {selected} is currently: **{status}**")
