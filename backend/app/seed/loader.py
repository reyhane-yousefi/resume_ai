import json
from pathlib import Path


BASE_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "data"
    / "v1"
)


class DataLoader:

    @staticmethod
    def load(relative_path: str):

        file_path = BASE_PATH / relative_path

        if not file_path.exists():
            raise FileNotFoundError(
                f"{file_path} not found."
            )

        with open(
            file_path,
            "r",
            encoding="utf-8",
        ) as file:

            return json.load(file)

    @staticmethod
    def load_directory(directory: str):

        directory_path = BASE_PATH / directory

        if not directory_path.exists():
            return []

        items = []

        for file in directory_path.rglob("*.json"):

            with open(
                file,
                "r",
                encoding="utf-8",
            ) as f:

                data = json.load(f)

                if isinstance(data, list):
                    items.extend(data)
                else:
                    items.append(data)

        return items