import streamlit as st
import database as db

def init_session_state():
    """Initialize session state variables"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'user_email' not in st.session_state:
        st.session_state.user_email = None

def show_login_page():
    """Display login page"""
    st.title("🍎 AI-Powered Food Nutrition")
    st.subheader("Login")
    
    with st.form("login_form"):
        username = st.text_input("Username or Email")
        password = st.text_input("Password", type="password")
        submit_button = st.form_submit_button("Login")
        
        if submit_button:
            if username and password:
                user = db.authenticate_user(username, password)
                if user:
                    st.session_state.authenticated = True
                    st.session_state.user_id = user['id']
                    st.session_state.username = user['username']
                    st.session_state.user_email = user['email']
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid username or password")
            else:
                st.error("Please fill in all fields")

def show_signup_page():
    """Display signup page"""
    st.title("🍎 AI-Powered Food Nutrition")
    st.subheader("Sign Up")
    
    with st.form("signup_form"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submit_button = st.form_submit_button("Sign Up")
        
        if submit_button:
            if username and email and password and confirm_password:
                if password != confirm_password:
                    st.error("Passwords do not match")
                else:
                    user_id = db.create_user(username, email, password)
                    if user_id:
                        st.success("Account created successfully! Please login.")
                        st.session_state.show_login = True
                    else:
                        st.error("Error creating account. Username or email may already exist.")
            else:
                st.error("Please fill in all fields")

def logout():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.user_email = None
    st.rerun()

def require_auth():
    """Check if user is authenticated, redirect to login if not"""
    init_session_state()
    if not st.session_state.authenticated:
        return False
    return True

