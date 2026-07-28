import bcrypt
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT"))  # This line reads your cloud port securely
    )
def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against a hash."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def validate_password_strength(password: str) -> tuple[bool, str]:
    """Validate password requirements."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not any(char.isupper() for char in password):
        return False, "Password must contain at least one uppercase letter."
    if not any(char.islower() for char in password):
        return False, "Password must contain at least one lowercase letter."
    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one number."
    if not any(char in "!@#$%^&*(),.?\":{}|<>" for char in password):
        return False, "Password must contain at least one special character."
    return True, ""

def register_user(username: str, password: str) -> tuple[bool, str]:
    """Register a new user with username and hashed password."""
    if not username or not password:
        return False, "Username and password cannot be empty."
    
    is_valid, msg = validate_password_strength(password)
    if not is_valid:
        return False, msg

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            return False, "Username already exists. Please choose another."
        
        pwd_hash = hash_password(password)
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (%s, %s)",
            (username, pwd_hash)
        )
        conn.commit()
        return True, "Account created successfully! Please log in."
    except Exception as e:
        return False, f"Database error: {str(e)}"
    finally:
        if 'cursor' in locals() and cursor: cursor.close()
        if 'conn' in locals() and conn: conn.close()

def authenticate_user(username: str, password: str) -> tuple[bool, str, int | None]:
    """Authenticate a user by username and password."""
    if not username or not password:
        return False, "Please fill in all fields.", None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT id, password_hash FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        
        if user and verify_password(password, user['password_hash']):
            return True, "Login successful!", user['id']
        else:
            return False, "Invalid username or password.", None
    except Exception as e:
        return False, f"Database error: {str(e)}", None
    finally:
        if 'cursor' in locals() and cursor: cursor.close()
        if 'conn' in locals() and conn: conn.close()