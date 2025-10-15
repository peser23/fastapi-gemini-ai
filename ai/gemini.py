from dotenv import load_dotenv
from .base import AIPlatform
from google import generativeai as genai
from utils import *
import os

class Gemini(AIPlatform):
    def __init__(self):
        self.system_prompt = load_system_prompt()
        load_dotenv()
        # Retrieve the API key
        google_api_key = os.getenv("GOOGLE_API_KEY")
        genai.configure(api_key=google_api_key)
        self.model = genai.GenerativeModel(model_name="gemini-2.5-flash-preview-09-2025")

    
    def chat(self, prompt: str) -> str:
        if self.system_prompt:
            prompt = f"{self.system_prompt}\n\n{prompt}"
        response = self.model.generate_content(prompt)
        return response.text