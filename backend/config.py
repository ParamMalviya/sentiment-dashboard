from dotenv import load_dotenv
import os

load_dotenv()

port = os.getenv('PORT')
history_limit = os.getenv('HISTORY_LIMIT')