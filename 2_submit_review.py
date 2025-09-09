import streamlit as st

st.title("✍️ Submit Review / Complaint")

with st.form("complaint_form"):
    product = st.text_input("Product Name")
    rating = st.slider("Rating", 1, 5)
    review = st.text_area("Write your review or complaint")
    uploaded_file = st.file_uploader("Upload Evidence (image/doc)", type=["jpg", "png", "pdf"])

    submitted = st.form_submit_button("Submit Complaint")
    if submitted:
        st.success("✅ Your complaint has been submitted!")
