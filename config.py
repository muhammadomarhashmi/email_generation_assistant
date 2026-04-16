import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

MODEL_A = "google/gemini-3-flash-preview"
MODEL_B = "openai/gpt-4.1"

JUDGE_MODEL = "anthropic/claude-sonnet-4.6"
