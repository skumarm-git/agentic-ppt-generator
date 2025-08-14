# src/config.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """
    Configuration class for the application.
    It holds model names, API endpoints, and loads API keys from environment variables.
    """
    # Define constants at the class level
    MODEL_NAME = "mistral/mistral-small-latest"
    API_ENDPOINT = "https://api.mistral.ai/v1"
    TOPIC_PLACEHOLDER = "{topic}"

    def __init__(self):
        """
        THE DEFINITIVE FIX: Load the API key as an INSTANCE variable.
        This ensures that when we create a Config object in our tests,
        it actively checks the (mocked) environment.
        """
        self.MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
        self.SERPER_API_KEY = os.getenv("SERPER_API_KEY")
        
        # Validate that the required API key is set.
        if not self.MISTRAL_API_KEY:
            raise ValueError("MISTRAL_API_KEY is not set in the environment or .env file.")