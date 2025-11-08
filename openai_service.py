from config import OPENAI_API_KEY
import json

def analyze_meal_nutrition(ingredients, user_profile, language='en'):
    """Analyze meal nutrition using OpenAI API"""
    
    # Prepare user context
    age = user_profile.get('age', 'N/A')
    height = user_profile.get('height_cm', 'N/A')
    weight = user_profile.get('weight_kg', 'N/A')
    health_details = user_profile.get('health_details', 'None')
    additional_info = user_profile.get('additional_info', 'None')
    
    # Create prompt in the user's preferred language
    prompt = f"""You are a nutritionist AI assistant. Analyze the following meal ingredients and provide recommendations based on the user's profile.

User Profile:
- Age: {age}
- Height: {height} cm
- Weight: {weight} kg
- Health Details: {health_details}
- Additional Information: {additional_info}

Meal Ingredients:
{ingredients}

Please provide:
1. Analysis of whether this meal is suitable for the user based on their body details and health conditions
2. Nutritional information about the meal
3. If the meal is not suitable, provide specific recommendations for better alternatives (include specific ingredients or nutrients)
4. Explain why the recommendations are better for this user

Respond in {language} language. Format your response as JSON with the following structure:
{{
    "is_suitable": true/false,
    "analysis": "detailed analysis text",
    "nutritional_info": "nutritional information",
    "recommendations": "specific recommendations if not suitable",
    "reasoning": "explanation of recommendations"
}}"""
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional nutritionist AI assistant. Provide accurate, helpful nutritional analysis and recommendations. Always respond in valid JSON format when requested."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        result = response.choices[0].message.content
        
        # Try to parse as JSON, if not return as text
        try:
            return json.loads(result)
        except:
            return {
                "is_suitable": None,
                "analysis": result,
                "nutritional_info": "",
                "recommendations": "",
                "reasoning": ""
            }
    except Exception as e:
        return {
            "error": str(e),
            "is_suitable": None,
            "analysis": f"Error analyzing meal: {str(e)}",
            "nutritional_info": "",
            "recommendations": "",
            "reasoning": ""
        }

def transcribe_audio_with_whisper(audio_file_path, language=None):
    """Transcribe audio using OpenAI Whisper API"""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        # Map language codes for Whisper (it uses ISO 639-1 codes)
        language_map = {
            'en': 'en', 'es': 'es', 'fr': 'fr', 'de': 'de', 'it': 'it',
            'pt': 'pt', 'hi': 'hi', 'zh': 'zh', 'ja': 'ja', 'ko': 'ko'
        }
        whisper_lang = language_map.get(language, None) if language else None
        
        with open(audio_file_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language=whisper_lang  # None for auto-detection
            )
        return transcript.text
    except Exception as e:
        return f"Error transcribing audio: {str(e)}"

def text_to_speech(text, language='en', output_path='output.mp3'):
    """Convert text to speech using OpenAI TTS API"""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        # Map language codes to TTS voices
        # OpenAI TTS supports: alloy, echo, fable, onyx, nova, shimmer
        voice_map = {
            'en': 'alloy',
            'es': 'echo',
            'fr': 'fable',
            'de': 'onyx',
            'it': 'nova',
            'pt': 'shimmer',
            'hi': 'alloy',  # Hindi may not be fully supported, using default
            'zh': 'echo',
            'ja': 'fable',
            'ko': 'onyx'
        }
        
        voice = voice_map.get(language[:2].lower() if language else 'en', 'alloy')
        
        response = client.audio.speech.create(
            model="tts-1",
            voice=voice,
            input=text
        )
        
        # Save to file
        response.stream_to_file(output_path)
        
        return output_path
    except Exception as e:
        return f"Error generating speech: {str(e)}"

