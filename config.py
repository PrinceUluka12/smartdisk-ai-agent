import os

# Optional OpenAI key for AI explanations
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
USE_AI = True if OPENAI_API_KEY else False