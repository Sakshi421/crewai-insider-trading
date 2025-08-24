import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

SEC_API_KEY = os.getenv("SEC_API_KEY")

