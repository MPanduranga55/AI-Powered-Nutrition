import streamlit as st
import database as db
from auth import init_session_state, show_login_page, show_signup_page, logout, require_auth
from pages.profile import show_profile_page
from pages.meal_analysis import show_meal_analysis_page

# Page configuration
st.set_page_config(
    page_title="AI-Powered Food Nutrition",
    page_icon="🍎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
init_session_state()

# Initialize database
if 'db_initialized' not in st.session_state:
    with st.spinner("Initializing database..."):
        if db.init_database():
            st.session_state.db_initialized = True
        else:
            st.session_state.db_initialized = False
            st.error("⚠️ Failed to initialize database. Please check your MySQL connection and ensure the database 'nutrition' exists.")

# Sidebar navigation
if st.session_state.authenticated:
    st.sidebar.title("🍎 Nutrition App")
    st.sidebar.markdown(f"Welcome, **{st.session_state.username}**!")
    
    # Navigation
    page = st.sidebar.radio(
        "Navigate",
        ["Meal Analysis", "Profile", "Logout"]
    )
    
    if page == "Logout":
        logout()
    elif page == "Profile":
        show_profile_page()
    else:  # Meal Analysis (default)
        show_meal_analysis_page()
else:
    # Login/Signup page
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    
    with tab1:
        show_login_page()
    
    with tab2:
        show_signup_page()

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>AI-Powered Food Nutrition © 2024</div>",
    unsafe_allow_html=True
)

