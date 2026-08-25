from app.ai.llm.models import LLMModel

from app.ai.llm.mock_provider import MockProvider
from app.ai.llm.openai_provider import OpenAIProvider
from app.ai.llm.ollama_provider import OllamaProvider

from app.ai.llm.response_parser import ResponseParser


class LLMService:

    @staticmethod
    def get_provider(
        model: LLMModel,
    ):

        providers = {
            "mock": MockProvider,
            "openai": OpenAIProvider,
            "ollama": OllamaProvider,
        }

        provider = providers.get(
            model.provider
        )

        if not provider:
            raise ValueError(
                f"Unsupported provider: {model.provider}"
            )

        return provider()


    @classmethod
    def generate(
        cls,
        *,
        system_prompt: str,
        user_prompt: str,
        model: LLMModel = LLMModel.MOCK,
    ) -> str:

        provider = cls.get_provider(
            model,
        )

        response = provider.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            model=model.model_name,
            temperature=model.temperature,
            max_tokens=model.max_tokens,
        )


        if isinstance(
            response,
            dict,
        ):

            text = response.get(
                "response",
                "",
            )

        else:

            text = (
                response
                .choices[0]
                .message
                .content
            )


        return ResponseParser.clean(
            text,
        )