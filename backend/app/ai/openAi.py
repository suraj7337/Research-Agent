
from openai import AzureOpenAI

from .base import BaseLLM
from ..config.settings import settings

AZURE_OPENAI_API_ENDPOINT = settings.AZURE_OPENAI_API_ENDPOINT
AZURE_OPENAI_API_VERSION = settings.AZURE_OPENAI_API_VERSION
AZURE_API_KEY = settings.AZURE_API_KEY
AZURE_OPENAI_MODEL = settings.AZURE_OPENAI_MODEL

class OpenAILLM(BaseLLM):

    def __init__(self, system_prompt: str = None):
        self.system_prompt = system_prompt

        self.client = AzureOpenAI(
            api_key=AZURE_API_KEY,
            api_version=AZURE_OPENAI_API_VERSION,
            azure_endpoint=AZURE_OPENAI_API_ENDPOINT
        )
    
    async def generate(self, prompt:str, temperature:float = 0.3)->str:
        response = self.client.chat.completions.create(
            model = AZURE_OPENAI_MODEL,
            messages=[
                {
                    "role":"user",
                    "content": prompt
                }
            ]
        )
        return response.choices[0].message.content
