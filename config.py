import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    BASE_URL = os.getenv("BASE_URL")
    LOGIN = os.getenv("USER_LOGIN")
    PASSWORD = os.getenv("USER_PASSWORD")
    X_API_KEY = os.getenv("X_API_KEY")
