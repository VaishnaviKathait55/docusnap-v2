# constants, API setup, and other configuration settings

import os 
from dotenv import load_dotenv

load_dotenv()

# API KEY
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL = 'llama-3.3-70b-versatile'
TEMPERATURE = 0

CHUNK_SIZE=3000
CHUNK_OVERLAP=200

CHAIN_TYPE='map_reduce'