# Quick Start Guide

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Setup MySQL Database

```sql
CREATE DATABASE nutrition;
```

## 3. Run the Application

```bash
streamlit run app.py
```

## 4. First Time Usage

1. **Sign Up**: Create your account with username, email, and password
2. **Login**: Use your credentials to login
3. **Complete Profile**: 
   - Enter your age, height (cm), weight (kg)
   - Add health details (allergies, conditions, etc.)
   - Add additional information (fitness goals, activity level)
   - Select your preferred language
4. **Analyze Meals**:
   - Enter ingredients via text or voice
   - Get AI-powered nutrition analysis
   - Listen to results via voice output

## Features

✅ **User Authentication**: Secure signup and login
✅ **Profile Management**: Store body details and health information  
✅ **Meal Analysis**: AI-powered nutrition analysis
✅ **Voice Input**: Record or upload audio with Whisper transcription
✅ **Voice Output**: Listen to analysis results
✅ **Multilingual**: Supports multiple languages
✅ **MySQL Storage**: All data stored in database

## Supported Languages

- English (en)
- Spanish (es)
- French (fr)
- German (de)
- Italian (it)
- Portuguese (pt)
- Hindi (hi)
- Chinese (zh)
- Japanese (ja)
- Korean (ko)

## Troubleshooting

**Database Connection Error**: 
- Ensure MySQL is running
- Verify database 'nutrition' exists
- Check credentials in config.py

**Audio Issues**:
- Use file upload if recording doesn't work
- Supported formats: WAV, MP3, M4A, OGG

**OpenAI API Error**:
- Verify API key in config.py
- Check API credits
- Ensure access to GPT-4, Whisper, and TTS

