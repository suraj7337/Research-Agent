import google.generativeai as genai

from .base import BaseLLM
from ..config.settings import settings

GEMINI_MODEL = settings.GEMINI_MODEL

class GeminiLLM(BaseLLM):
    def __init__(self, api_key:str, system_prompt:str = None):
        self.api_key = api_key
        self.system_prompt = system_prompt
        genai.configure(api_key=self.api_key)

        self.model = genai.GenerativeModel(GEMINI_MODEL)

    async def generate(self, prompt: str, temperature:float=0.3)->str:
        response = self.model.generate_content(prompt)
        return response