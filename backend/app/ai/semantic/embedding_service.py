import hashlib
import re


class EmbeddingService:

    VECTOR_SIZE = 256

    @classmethod
    def embed(
        cls,
        text: str,
    ) -> list[float]:

        if not text:
            return []

        vector = [0.0] * cls.VECTOR_SIZE

        tokens = cls._tokenize(text)

        for token in tokens:

            hashed = hashlib.sha256(
                token.encode()
            ).hexdigest()

            index = (
                int(
                    hashed,
                    16,
                )
                %
                cls.VECTOR_SIZE
            )

            vector[index] += 1.0


        return cls._normalize(
            vector
        )


    @staticmethod
    def _tokenize(
        text: str,
    ) -> list[str]:

        return re.findall(
            r"[a-zA-Z0-9+#.]+",
            text.lower(),
        )


    @staticmethod
    def _normalize(
        vector: list[float],
    ) -> list[float]:

        magnitude = sum(
            value * value
            for value in vector
        ) ** 0.5

        if magnitude == 0:
            return vector

        return [
            round(
                value / magnitude,
                4,
            )
            for value in vector
        ]