from dataclasses import dataclass
from enum import Enum, auto


@dataclass(frozen=True)
class ModelConfig:
    provider: str
    model_name: str
    temperature: float
    max_tokens: int


class LLMModel(Enum):

    GPT_4O = ModelConfig(
        provider="openai",
        model_name="gpt-4o",
        temperature=0.2,
        max_tokens=3000,
    )

    GPT_4O_MINI = ModelConfig(
        provider="openai",
        model_name="gpt-4o-mini",
        temperature=0.2,
        max_tokens=3000,
    )

    MOCK = ModelConfig(
        provider="mock",
        model_name="mock",
        temperature=0,
        max_tokens=0,
    )

    OLLAMA_LLAMA3 = ModelConfig(
        provider="ollama",
        model_name="llama3",
        temperature=0.2,
        max_tokens=3000,
    )

    @property
    def provider(self):
        return self.value.provider

    @property
    def model_name(self):
        return self.value.model_name

    @property
    def temperature(self):
        return self.value.temperature

    @property
    def max_tokens(self):
        return self.value.max_tokens


class LLMTask(Enum):

    RESUME_ANALYSIS = auto()

    RESUME_REWRITE = auto()

    COVER_LETTER = auto()

    INTERVIEW = auto()

    CHAT = auto()

    SKILL_GAP = auto()