import mysql.connector
from mysql.connector import Error
import bcrypt
from config import DB_CONFIG
import streamlit as st

def get_db_connection():
    """Create and return database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        st.error(f"Error connecting to MySQL: {e}")
        return None

def init_database():
    """Initialize database tables if they don't exist"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create user_profiles table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_profiles (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    age INT,
                    height_cm DECIMAL(5,2),
                    weight_kg DECIMAL(5,2),
                    health_details TEXT,
                    additional_info TEXT,
                    preferred_language VARCHAR(10) DEFAULT 'en',
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    UNIQUE KEY unique_user_profile (user_id)
                )
            """)
            
            # Create meal_analysis table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS meal_analysis (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    ingredients TEXT NOT NULL,
                    analysis_result TEXT,
                    recommendations TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            connection.commit()
            cursor.close()
            connection.close()
            return True
        return False
    except Error as e:
        # Don't show error in UI during initialization, just return False
        print(f"Error initializing database: {e}")
        return False

def hash_password(password):
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, password_hash):
    """Verify a password against its hash"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def create_user(username, email, password):
    """Create a new user"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            password_hash = hash_password(password)
            cursor.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
                (username, email, password_hash)
            )
            connection.commit()
            user_id = cursor.lastrowid
            cursor.close()
            connection.close()
            return user_id
    except Error as e:
        st.error(f"Error creating user: {e}")
        return None

def authenticate_user(username, password):
    """Authenticate user and return user data"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM users WHERE username = %s OR email = %s",
                (username, username)
            )
            user = cursor.fetchone()
            cursor.close()
            connection.close()
            
            if user and verify_password(password, user['password_hash']):
                return user
            return None
    except Error as e:
        st.error(f"Error authenticating user: {e}")
        return None

def get_user_profile(user_id):
    """Get user profile data"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM user_profiles WHERE user_id = %s",
                (user_id,)
            )
            profile = cursor.fetchone()
            cursor.close()
            connection.close()
            return profile
    except Error as e:
        st.error(f"Error getting user profile: {e}")
        return None

def update_user_profile(user_id, age, height_cm, weight_kg, health_details, additional_info, preferred_language='en'):
    """Update or create user profile"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            # Check if profile exists
            cursor.execute("SELECT id FROM user_profiles WHERE user_id = %s", (user_id,))
            profile = cursor.fetchone()
            
            if profile:
                cursor.execute("""
                    UPDATE user_profiles 
                    SET age = %s, height_cm = %s, weight_kg = %s, 
                        health_details = %s, additional_info = %s, preferred_language = %s
                    WHERE user_id = %s
                """, (age, height_cm, weight_kg, health_details, additional_info, preferred_language, user_id))
            else:
                cursor.execute("""
                    INSERT INTO user_profiles 
                    (user_id, age, height_cm, weight_kg, health_details, additional_info, preferred_language)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (user_id, age, height_cm, weight_kg, health_details, additional_info, preferred_language))
            
            connection.commit()
            cursor.close()
            connection.close()
            return True
    except Error as e:
        st.error(f"Error updating user profile: {e}")
        return False

def save_meal_analysis(user_id, ingredients, analysis_result, recommendations):
    """Save meal analysis to database"""
    try:
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO meal_analysis (user_id, ingredients, analysis_result, recommendations)
                VALUES (%s, %s, %s, %s)
            """, (user_id, ingredients, analysis_result, recommendations))
            connection.commit()
            cursor.close()
            connection.close()
            return True
    except Error as e:
        st.error(f"Error saving meal analysis: {e}")
        return False

