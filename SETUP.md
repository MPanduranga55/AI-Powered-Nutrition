# Setup Guide for AI-Powered Food Nutrition App

## Prerequisites

1. **Python 3.8 or higher** installed on your system
2. **MySQL Server** installed and running
3. **OpenAI API Key** (already configured in config.py)

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. MySQL Database Setup

1. Make sure MySQL Server is running
2. Create the database:
   ```sql
   CREATE DATABASE nutrition;
   ```
3. The application will automatically create all required tables on first run

### 3. Verify Configuration

Check `config.py` to ensure:
- OpenAI API key is correct
- MySQL connection details are correct:
  - Host: localhost (or your MySQL host)
  - User: root
  - Password: Pandu@1005
  - Database: nutrition
  - Port: 3306

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## Troubleshooting

### Database Connection Issues

- Ensure MySQL is running: `mysql -u root -p`
- Verify database exists: `SHOW DATABASES;`
- Check MySQL credentials in `config.py`

### Audio Recording Issues

- If audio recorder doesn't work, you can still use file upload
- Make sure your browser has microphone permissions
- For file upload, supported formats: WAV, MP3, M4A, OGG

### OpenAI API Issues

- Verify your API key is valid
- Check you have sufficient API credits
- Ensure you have access to GPT-4, Whisper, and TTS models

## Features

- ✅ User authentication (Sign up/Login)
- ✅ User profile management
- ✅ Meal analysis with AI
- ✅ Voice input (Whisper STT)
- ✅ Voice output (OpenAI TTS)
- ✅ Multilingual support
- ✅ MySQL database integration

## Usage

1. **Sign Up**: Create a new account
2. **Login**: Access your account
3. **Complete Profile**: Add your age, height, weight, health details
4. **Analyze Meals**: 
   - Enter ingredients via text or voice
   - Get AI-powered analysis
   - Listen to results via voice output

## Notes

- All data is stored in MySQL database
- Audio files are processed temporarily and deleted after transcription
- OpenAI API is used for all AI features (GPT-4, Whisper, TTS)
- The app supports multiple languages for input and output

