from .config.settings import settings

from .ai.gemini import GeminiLLM
from .ai.openAi import OpenAILLM

GEMINI_API_KEY = settings.GEMINI_API_KEY

# ai_provider = GeminiLLM(
#     api_key=GEMINI_API_KEY
# )

ai_provider = OpenAILLM()