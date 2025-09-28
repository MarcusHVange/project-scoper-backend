import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import sys

sys.path.append("./")

load_dotenv()

class AppConfig(BaseSettings):
    AZURE_OPENAI_KEY: str = os.getenv("AZURE-OPENAI-KEY")
    AZURE_OPENAI_ENDPOINT: str = os.getenv("AZURE-OPENAI-ENDPOINT")
    AZURE_OPENAI_VERSION: str = os.getenv("AZURE-OPENAI-VERSION")
    AZURE_OPENAI_DEPLOYMENT: str = os.getenv("AZURE-OPENAI-DEPLOYMENT")