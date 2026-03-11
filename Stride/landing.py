import streamlit as st

st.set_page_config(
    page_title = "Stride Financial Tracker",
    layout = "wide"
)

st.space("xxlarge")

st.title("Welcome to :green[Stride]!", text_alignment="center")

st.space("medium")

st.markdown("Take a :green[stride] towards financial freedom", text_alignment="center")

st.space("small")

with st.container(horizontal=True, horizontal_alignment="center"):
    if st.button("Sign In"):
        st.switch_page("pages/login.py")