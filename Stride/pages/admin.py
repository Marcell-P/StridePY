import streamlit as st
import pandas as pd
import re

# Variables

special_chars = "!@#$%^&*().,"

conn = st.connection("sql")

# Functions

# Lists all users



# Checks if name is fully alphabetical
def name_valid(a, b):
    if a.isalpha() and b.isalpha():
        return True
    else:
        return False

# Checks if an email is valid using regex logic
def email_valid(c):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if re.match(email_pattern, c):
        return True
    return False

# Requirements for special characters, numbers, length >= 14, and contains capital & lower letter
def pw_complexity(x):
    meets_special_req = any(char in special_chars for char in x)

    meets_num_req = any(char.isdigit() for char in x)

    meets_len_req = len(x) >= 14

    meets_cap_req = any(char.isupper() for char in x)

    meets_low_req = any(char.islower() for char in x)

    # Checks that all requirements are met
    if(meets_special_req and meets_num_req and meets_len_req and meets_cap_req and meets_low_req):
        return True
    else:
        return False

# Makes sure username is alphanumeric and at least 3 characters long
def username_valid(y):
    
    if y.isalnum() and len(y) >= 3:
        return True
    else:
        return False

# Makes sure the role is one of the valid options
def role_valid(z):
    if z == "User" or "Admin" or "SuperAdmin":
        return True
    else:
        return False


# Page setup
st.title("Administrative Portal", text_alignment = "center")


# User list
df = pd.DataFrame({
    "Username": ["marcell"],
    "Role": ["User"],
    "Last Active": ["00/00/0000"]
    })
st.dataframe(df, hide_index=True)


# User manipulation container
with st.container(horizontal=True, horizontal_alignment="center"):

    # User creation popover
    with st.popover("Create new user"):
        st.space("small")

        firstname_new = st.text_input("First Name:", max_chars=20)
        lastname_new = st.text_input("Last Name:", max_chars=20)
        email_new = st.text_input("Email:", max_chars=50, placeholder="name@example.com")
        username_new = st.text_input("Username:", max_chars=20)
        password_new = st.text_input("Password:", type= "password", max_chars=16)
        role_new = st.selectbox("Role:", ("","User","Admin","Super Admin"), accept_new_options=False)
        
        # Error handling for invalid fields
        if st.button("Create") and pw_complexity(password_new) and username_valid(username_new) and role_valid(role_new) and name_valid(firstname_new,lastname_new) and email_valid(email_new):
            st.success(f"Created user {username_new}!")
        
        elif not pw_complexity(password_new):
            st.error("Your password does not meet the length/complexity requirements!")
        elif not username_valid(username_new):
            st.error("Invalid Username!")
        elif not role_valid(role_new):
            st.error("Please select a pre-existing role!")
        elif not name_valid(firstname_new,lastname_new):
            st.error("Please enter a valid name")
        elif not email_valid(email_new):
            st.error("Invalid email address")
        else:
            pass
        


    
    # Change password popover
    with st.popover("Change Password"):
        user_query = st.selectbox("User Search:",("","john","jane","adam"), accept_new_options=False)

        if user_query != "":
            change_pw = st.text_input("Password", type="password", max_chars=16)
        
        if st.button("Update") and change_pw == "":
            st.success(f"Updated {user_query} successfully!")
    
    # Change role popover
    with st.popover("Change Role"):
        user_query = st.selectbox("User Search:",(""), key = "user_role_change")
        
        if user_query != "":
            role_change = st.selectbox("Role:", ("","Disabled","User","Admin","Super Admin"), key="role_change")

        

    

        
            

