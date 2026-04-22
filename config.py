import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
    API_KEY = os.getenv("API_KEY", "test-api-key-2024")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))
    
    # API Endpoints
    CHECK_ORDER_ENDPOINT = f"{API_BASE_URL}/check-order"
    PROCESS_RETURN_ENDPOINT = f"{API_BASE_URL}/process-return"

config = Config()