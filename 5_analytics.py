import streamlit as st

st.title("📈 Analytics Dashboard")

st.markdown("Here you can embed your **Power BI report** or show Streamlit charts.")

# Example: Embed Power BI via iframe
powerbi_url = "https://app.powerbi.com/view?r=xxxx"  # Replace with your link
st.markdown(f"""
<iframe width="100%" height="500" src="{powerbi_url}" frameborder="0" allowFullScreen="true"></iframe>
""", unsafe_allow_html=True)
