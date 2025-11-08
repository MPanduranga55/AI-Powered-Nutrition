# AI-Powered Food Nutrition App

A Streamlit-based web application that provides AI-powered nutritional analysis and recommendations based on user profiles and meal ingredients.

## Features

- **User Authentication**: Sign up and login functionality
- **User Profile**: Store age, height, weight, health details, and additional information
- **Meal Analysis**: Analyze meal ingredients for nutritional suitability
- **AI Recommendations**: Get personalized dietary recommendations
- **Voice Input/Output**: Support for voice input (STT) and output (TTS) using Whisper
- **Multilingual Support**: Works in multiple languages
- **MySQL Integration**: Stores user data and meal analysis history

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **MySQL Database Setup**:
   - Make sure MySQL is running
   - Create a database named `nutrition`
   - The app will automatically create required tables on first run

3. **Configuration**:
   - Update `config.py` with your OpenAI API key and MySQL credentials if needed

4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## Usage

1. **Sign Up**: Create a new account with username, email, and password
2. **Login**: Login with your credentials
3. **Complete Profile**: Enter your age, height, weight, health details, and preferred language
4. **Analyze Meals**: 
   - Enter ingredients via text or voice
   - Get AI-powered analysis and recommendations
   - Listen to results via voice output

## Technologies Used

- Streamlit: Web framework
- OpenAI API: GPT-4 for nutrition analysis, Whisper for STT, TTS for voice output
- MySQL: Database storage
- bcrypt: Password hashing
- Python: Backend language

## Notes

- Ensure MySQL is running before starting the app
- OpenAI API key is required for AI features
- Voice input requires microphone access
- Make sure you have sufficient OpenAI API credits

