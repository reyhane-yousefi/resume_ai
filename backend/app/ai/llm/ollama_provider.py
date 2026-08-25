import httpx

from .base_provider import BaseLLMProvider


class OllamaProvider(BaseLLMProvider):

    URL = "http://localhost:11434/api/generate"


    def generate(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        model: str,
        temperature: float,
        max_tokens: int,
    ):


        response = httpx.post(

            self.URL,

            json={

                "model": model,

                "system": system_prompt,

                "prompt": user_prompt,

                "stream": False,

                "options": {

                    "temperature": temperature,

                    "num_predict": max_tokens,

                },

            },

            timeout=60,

        )


        response.raise_for_status()


        return response.json()