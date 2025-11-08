import streamlit as st
import database as db
from auth import require_auth

def show_profile_page():
    """Display user profile page"""
    if not require_auth():
        st.warning("Please login to access your profile")
        return
    
    st.title("👤 User Profile")
    
    # Get existing profile
    profile = db.get_user_profile(st.session_state.user_id)
    
    # Language selection
    languages = {
        'English': 'en',
        'Spanish': 'es',
        'French': 'fr',
        'German': 'de',
        'Italian': 'it',
        'Portuguese': 'pt',
        'Hindi': 'hi',
        'Chinese': 'zh',
        'Japanese': 'ja',
        'Korean': 'ko'
    }
    
    with st.form("profile_form"):
        st.subheader("Personal Information")
        
        col1, col2 = st.columns(2)
        with col1:
            age_val = int(profile['age']) if profile and profile.get('age') else 25
            age = st.number_input("Age", min_value=1, max_value=120, value=age_val)
            
            height_val = float(profile['height_cm']) if profile and profile.get('height_cm') else 170.0
            height_cm = st.number_input("Height (cm)", min_value=50.0, max_value=300.0, value=height_val)
        
        with col2:
            weight_val = float(profile['weight_kg']) if profile and profile.get('weight_kg') else 70.0
            weight_kg = st.number_input("Weight (kg)", min_value=10.0, max_value=500.0, value=weight_val)
            
            lang_index = 0
            if profile and profile.get('preferred_language'):
                try:
                    lang_index = list(languages.values()).index(profile['preferred_language'])
                except ValueError:
                    lang_index = 0
            
            preferred_language = st.selectbox(
                "Preferred Language",
                options=list(languages.keys()),
                index=lang_index
            )
        
        health_details = st.text_area(
            "Health Details (e.g., diabetes, allergies, dietary restrictions)",
            value=profile.get('health_details', '') if profile else ""
        )
        
        additional_info = st.text_area(
            "Additional Information (e.g., fitness goals, activity level)",
            value=profile.get('additional_info', '') if profile else ""
        )
        
        submit_button = st.form_submit_button("Save Profile")
        
        if submit_button:
            language_code = languages[preferred_language]
            if db.update_user_profile(
                st.session_state.user_id, age, height_cm, weight_kg, 
                health_details, additional_info, language_code
            ):
                st.success("Profile updated successfully!")
                st.rerun()
            else:
                st.error("Error updating profile")

