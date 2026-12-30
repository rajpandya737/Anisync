import os.path
import secrets
from datetime import timedelta

import dotenv

dotenv_path = os.path.join(os.path.dirname(__file__), "instance", ".env")
dotenv.load_dotenv(dotenv_path)
TEST_MODE = os.getenv("TEST_MODE") == "1"

# Flask config
HOST = "0.0.0.0"
PORT = 8000
DEBUG = TEST_MODE
SESSION_LIFETIME = timedelta(days=1)

# Render supplies a persistent key. Local runs can use a temporary one.
SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)

# Anime list config
START = 0
END = 300


# Database config
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "translated_anime_list.sqlite")
