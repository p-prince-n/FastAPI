from jose import JWTError, jwt
from datetime import datetime, timedelta
from .config import settings


SECRET_KEY=settings.secret_key
ALGORITHM=settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=settings.access_token_expire_minutes




def generate_access_token(data: dict) -> str:
    to_encode=data.copy()
    exp=datetime.now()+ timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"expire": exp.timestamp()})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(data:str) -> dict | None:
    try:
        payload=jwt.decode(data, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
    