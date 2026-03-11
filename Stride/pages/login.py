import streamlit as st


st.set_page_config(
    page_title = "Stride Login",
    layout = "wide"
)

st.space("xxlarge")

# Credit Variables
creditTotal = 0.00
creditScore = 0
cardCount = 0

# Loan Variables
loanTotal = 0.00
loanCount = 0

# Fixed Expense Variables
subscriptionTotal = 0.00
subscriptionCount = 0
rentTotal = 0.00

# Bank Variables
bankTotal = 0.00

# Income Variables
paycheckTotal = 0.00
interestTotal = 0.00

# Investment Variables
stocksTotal = 0.00
hysaTotal = 0.00
hysaAPY = 0.00
hysaMonthly = 0.00
hysaYearly = 0.00

# Page setup
st.title(":green[Stride] Finance Tracker", text_alignment = "center")

# Login form
with st.form("Login"):
    st.write("Please enter your credentials below")
    
    username = st.text_input("Username", max_chars=20)
    password = st.text_input("Password", type= "password", max_chars=16)

    submit = st.form_submit_button("Login")

    if submit:
        st.error("Incorrect Username/Password!")
