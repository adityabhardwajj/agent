import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    DEMO_MODE = os.getenv("DEMO_MODE", "false").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "nexus_agent.log")
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    TIMEOUT = int(os.getenv("TIMEOUT", "30"))

    @classmethod
    def validate(cls):
        if not cls.DEMO_MODE and not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required when not in demo mode. Please set it in .env file or enable DEMO_MODE=true.")
        return True