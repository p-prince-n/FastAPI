import hashlib
from passlib.context import CryptContext


hash_context=CryptContext(schemes=['bcrypt'], deprecated="auto")

def pass_to_hash(password:str) -> str:
    encode_pass=hashlib.sha256(password.encode()).hexdigest()
    return hash_context.hash(encode_pass)


def verify_pass(hash_password:str, user_password: str) -> bool:
    encode_pass=hashlib.sha256(user_password.encode()).hexdigest()
    return hash_context.verify( encode_pass, hash_password)