import json


class ResponseParser:

    @staticmethod
    def clean(
        text: str,
    ) -> str:

        if not text:
            return ""

        cleaned = text.strip()

        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]

        elif cleaned.startswith("```"):
            cleaned = cleaned[3:]

        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]

        return cleaned.strip()

    @staticmethod
    def parse(
        text: str,
    ) -> dict:

        cleaned = ResponseParser.clean(
            text,
        )

        if not cleaned:
            return {
                "error": "Empty LLM response",
                "raw_response": "",
            }

        parsed = json.loads(
            cleaned,
        )

        if not isinstance(parsed, dict):
            return {
                "error": "LLM response must be a JSON object",
                "raw_response": cleaned,
            }

        return parsed