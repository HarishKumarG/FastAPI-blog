import sys
import bcrypt
import passlib.hash

print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print(f"bcrypt version: {bcrypt.__version__ if hasattr(bcrypt, '__version__') else 'No __version__ attribute'}")
print(f"passlib version: {passlib.__version__}")

# Test bcrypt hashing
try:
    hashed = bcrypt.hashpw(b'password', bcrypt.gensalt())
    print("bcrypt hashing successful!")
except Exception as e:
    print(f"bcrypt hashing failed: {str(e)}")

# Test passlib with bcrypt
try:
    pwd_context = passlib.context.CryptContext(schemes=["bcrypt"], deprecated="auto")
    hashed = pwd_context.hash("password")
    print("passlib with bcrypt hashing successful!")
except Exception as e:
    print(f"passlib with bcrypt failed: {str(e)}")
