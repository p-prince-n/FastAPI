from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_hostname:str
    db_username:str
    db_password:str
    db_name:str
    secret_key:str
    algorithm:str
    access_token_expire_minutes:int
    
    class Config:
        env_file=".env"
        env_file_encoding="utf-8"
    pass


settings=Settings()