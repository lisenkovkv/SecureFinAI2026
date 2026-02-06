from typing import List, Dict
import os

class LLMClient:
    def __init__(self, model: str):
        self.model = model
        self.api_key = os.getenv("LLM_API_KEY")
        if not self.api_key:
            raise RuntimeError("LLM_API_KEY is not set")

    def chat(self, messages: List[Dict[str, str]]) -> str:
        """
        messages = [
          {"role": "system", "content": "..."},
          {"role": "user", "content": "..."}
        ]
        """
        raise NotImplementedError
