from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str):
    # bcrypt supports max 72 bytes
    return pwd_context.hash(password[:72])

def verify_password(password: str, hash: str):
    return pwd_context.verify(password, hash)
