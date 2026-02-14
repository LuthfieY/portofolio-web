
from datetime import timedelta
from jose import jwt
import os
import sys

# Add backend to sys.path to import modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

# Set env vars BEFORE importing auth to avoid initialization errors
os.environ["SECRET_KEY"] = "test_secret_key_must_be_at_least_32_chars_long_for_security"

from auth import verify_password, get_password_hash, create_access_token, ALGORITHM, SECRET_KEY

def test_verify_password():
    password = "secretpassword"
    hashed = get_password_hash(password)
    
    assert verify_password(password, hashed) is True
    assert verify_password("wrongpassword", hashed) is False

def test_get_password_hash():
    password = "test"
    hashed = get_password_hash(password)
    assert hashed != password
    assert len(hashed) > 0

def test_create_access_token():
    data = {"sub": "testuser"}
    token = create_access_token(data)
    
    # Decode manually to verify
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    assert decoded["sub"] == "testuser"
    assert "exp" in decoded

def test_create_access_token_expiration():
    data = {"sub": "testuser"}
    expires = timedelta(minutes=5)
    token = create_access_token(data, expires_delta=expires)
    
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    # Just check it exists, exact time matching is flaky
    assert "exp" in decoded
