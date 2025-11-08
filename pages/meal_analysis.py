import streamlit as st
import database as db
import openai_service as openai_svc
from auth import require_auth
import os
import tempfile
import base64

try:
    from audio_recorder_streamlit import audio_recorder
    AUDIO_RECORDER_AVAILABLE = True
except ImportError:
    AUDIO_RECORDER_AVAILABLE = False
    st.warning("Audio recorder package not available. Please install: pip install streamlit-audio-recorder")

def show_meal_analysis_page():
    """Display meal analysis page"""
    if not require_auth():
        st.warning("Please login to access meal analysis")
        return
    
    st.title("🍽️ Meal Analysis")
    st.markdown("Enter the ingredients of your meal to get personalized nutrition analysis")
    
    # Get user profile
    profile = db.get_user_profile(st.session_state.user_id)
    if not profile or not profile.get('age'):
        st.warning("⚠️ Please complete your profile first to get accurate analysis!")
        if st.button("Go to Profile"):
            st.session_state.page = "profile"
            st.rerun()
        return
    
    preferred_language = profile.get('preferred_language', 'en')
    
    # Initialize ingredients in session state if not exists
    if 'ingredients' not in st.session_state:
        st.session_state.ingredients = ""
    
    # Input method selection
    input_method = st.radio(
        "Choose input method:",
        ["Text Input", "Voice Input"],
        horizontal=True,
        key="input_method"
    )
    
    if input_method == "Text Input":
        st.subheader("Enter Ingredients")
        ingredients_input = st.text_area(
            "List all ingredients separated by commas (e.g., chicken, rice, vegetables, olive oil)",
            height=150,
            placeholder="Enter ingredients here...",
            value=st.session_state.ingredients,
            key="ingredients_input"
        )
        # Update session state only if the input has changed
        if ingredients_input != st.session_state.ingredients:
            st.session_state.ingredients = ingredients_input
    
    else:  # Voice Input
        st.subheader("Voice Input")
        st.markdown("Upload an audio file or record your ingredients")
        
        # Option 1: File upload
        audio_file = st.file_uploader("Upload Audio File", type=["wav", "mp3", "m4a", "ogg"])
        
        # Option 2: Audio recorder (if available)
        if AUDIO_RECORDER_AVAILABLE:
            st.markdown("**Or record directly:**")
            audio_bytes = audio_recorder(
                text="Click to record ingredients",
                icon_size="2x",
                pause_threshold=3.0
            )
            
            if audio_bytes:
                st.audio(audio_bytes, format="audio/wav")
                
                # Save audio to temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                    tmp_file.write(audio_bytes)
                    tmp_audio_path = tmp_file.name
                
                # Transcribe using Whisper
                with st.spinner("Transcribing audio..."):
                    transcribed_text = openai_svc.transcribe_audio_with_whisper(tmp_audio_path, language=preferred_language)
                    if transcribed_text and not transcribed_text.startswith("Error"):
                        st.session_state.ingredients = transcribed_text
                        st.text_area("Transcribed Ingredients:", value=st.session_state.ingredients, height=100, key="transcribed_voice")
                    else:
                        st.error(transcribed_text)
                
                # Clean up temporary file
                if os.path.exists(tmp_audio_path):
                    try:
                        os.unlink(tmp_audio_path)
                    except:
                        pass
        
        # Process uploaded file
        if audio_file is not None:
            # Determine audio format
            file_ext = os.path.splitext(audio_file.name)[1].lower()
            audio_format = "audio/wav" if file_ext == ".wav" else "audio/mpeg" if file_ext == ".mp3" else "audio/ogg"
            st.audio(audio_file, format=audio_format)
            
            # Save uploaded file to temporary location
            with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
                tmp_file.write(audio_file.read())
                tmp_audio_path = tmp_file.name
            
            # Transcribe using Whisper
            with st.spinner("Transcribing audio..."):
                transcribed_text = openai_svc.transcribe_audio_with_whisper(tmp_audio_path, language=preferred_language)
                if transcribed_text and not transcribed_text.startswith("Error"):
                    st.session_state.ingredients = transcribed_text
                    st.text_area("Transcribed Ingredients:", value=st.session_state.ingredients, height=100, key="transcribed_upload")
                else:
                    st.error(transcribed_text)
            
            # Clean up temporary file
            if os.path.exists(tmp_audio_path):
                try:
                    os.unlink(tmp_audio_path)
                except:
                    pass
    
    # Display current ingredients for analysis
    if st.session_state.ingredients:
        st.info(f"**Current ingredients for analysis:** {st.session_state.ingredients}")
    
    # Analyze button
    if st.button("Analyze Meal", type="primary"):
        ingredients = st.session_state.ingredients
        if ingredients and ingredients.strip():
            with st.spinner("Analyzing meal nutrition..."):
                # Get analysis from OpenAI
                analysis_result = openai_svc.analyze_meal_nutrition(
                    ingredients, profile, preferred_language
                )
                
                if 'error' not in analysis_result:
                    # Display results
                    st.subheader("📊 Analysis Results")
                    
                    # Suitability indicator
                    if analysis_result.get('is_suitable'):
                        st.success("✅ This meal is suitable for you!")
                    elif analysis_result.get('is_suitable') == False:
                        st.warning("⚠️ This meal may not be the best fit for you")
                    else:
                        st.info("📋 Analysis completed")
                    
                    # Analysis details
                    st.markdown("### Analysis")
                    st.write(analysis_result.get('analysis', 'No analysis available'))
                    
                    # Nutritional information
                    if analysis_result.get('nutritional_info'):
                        st.markdown("### Nutritional Information")
                        st.write(analysis_result.get('nutritional_info'))
                    
                    # Recommendations
                    if analysis_result.get('recommendations'):
                        st.markdown("### 💡 Recommendations")
                        st.write(analysis_result.get('recommendations'))
                    
                    # Reasoning
                    if analysis_result.get('reasoning'):
                        st.markdown("### Reasoning")
                        st.write(analysis_result.get('reasoning'))
                    
                    # Save to database
                    db.save_meal_analysis(
                        st.session_state.user_id,
                        ingredients,
                        str(analysis_result.get('analysis', '')),
                        str(analysis_result.get('recommendations', ''))
                    )
                    
                    # Voice output option
                    st.markdown("---")
                    st.subheader("🔊 Voice Output")
                    if st.button("Listen to Analysis", key="listen_analysis"):
                        with st.spinner("Generating audio..."):
                            output_text = f"Analysis: {analysis_result.get('analysis', '')}. Recommendations: {analysis_result.get('recommendations', '')}"
                            
                            # Create temporary file for audio
                            tmp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                            tmp_audio_path = tmp_audio.name
                            tmp_audio.close()
                            
                            audio_path = openai_svc.text_to_speech(
                                output_text, 
                                language=preferred_language,
                                output_path=tmp_audio_path
                            )
                            
                            if audio_path and os.path.exists(audio_path) and not audio_path.startswith("Error"):
                                with open(audio_path, "rb") as audio_file:
                                    audio_bytes = audio_file.read()
                                    st.audio(audio_bytes, format="audio/mp3")
                                try:
                                    os.unlink(audio_path)
                                except:
                                    pass
                            else:
                                st.error(f"Error generating audio: {audio_path}")
                else:
                    st.error(f"Error: {analysis_result.get('error')}")
        else:
            st.error("Please enter ingredients before analyzing")

