import streamlit as st
from database import create_database, signup_user, login_user
from model import predict_rent

create_database()


st.set_page_config(
    page_title="House Rent Price Prediction",
    page_icon="🏠",
    layout="wide"
)


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "Login"

if "signup_success" not in st.session_state:
    st.session_state.signup_success = False


def login_page():
    st.title("🏠 House Rent Price Prediction")
    st.subheader("Login")

    if st.session_state.signup_success:
        st.success("Account created successfully!")
        st.session_state.signup_success = False

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username and password:
            user = login_user(username, password)

            if user:
                st.session_state.logged_in = True
                st.session_state.page = "Dashboard"
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")
        else:
            st.warning("Please enter username and password.")

    st.write("Don't have an account?")

    if st.button("Create Account"):
        st.session_state.page = "Signup"
        st.rerun()



def signup_page():
    st.title("🏠 House Rent Price Prediction")
    st.subheader("Create Account")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Signup"):
        if not username or not password or not confirm_password:
            st.warning("Please fill all fields.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            result = signup_user(username, password)

            if result:
             st.session_state.signup_success = True
             st.session_state.page = "Login"
             st.rerun()
            else:
                st.error("Username already exists.")

    if st.button("Back to Login"):
        st.session_state.page = "Login"
        st.rerun()



def dashboard():
    st.title("🏠 House Rent Price Prediction")

    st.sidebar.success("Welcome Farhan!")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "Login"
        st.rerun()

    st.header("Enter Property Details")

    location = st.text_input("Location")

    area = st.number_input(
        "Area (sq. ft.)",
        min_value=0
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=0,
        step=1
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=0,
        step=1
    )

    furnishing = st.selectbox(
        "Furnishing Status",
        [
            "Furnished",
            "Semi-Furnished",
            "Unfurnished"
        ]
    )

    property_type = st.selectbox(
        "Property Type",
        [
            "Apartment",
            "House",
            "Flat",
            "Other"
        ]
    )

    if st.button("Predict Rent"):

        if area == 0:
            st.warning("Please enter the property area.")

        else:
            
            predicted_rent = predict_rent(
            bedrooms,
            area,
            bathrooms
          )

            st.success("Prediction completed!")

            st.metric(
                "Estimated Monthly Rent",
                f"Rs. {predicted_rent:,.0f}"
            )

            st.info(
                "This is a simulated prediction for Assignment #2."
            )

if st.session_state.logged_in:

    dashboard()

else:

    if st.session_state.page == "Signup":
        signup_page()

    else:
        login_page()