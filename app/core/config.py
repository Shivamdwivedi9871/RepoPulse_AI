from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL:str
    DATABASE_USER:str
    DATABASE_PASSWORD:str
    DATABASE_NAME:str
    SECRET:str
    DISCORD_WEBHOOK_URL:str =""
    GEMINI_API_KEY:str=""
settings = Settings()
