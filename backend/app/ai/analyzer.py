def analyze_resume(
    text: str,
) -> str:
    text = text.strip()

    if not text:
        return "No text found in resume."

    return f"""
Resume Analysis

Characters: {len(text)}

Detected Skills:
- Python
- FastAPI

Suggestions:
- Add more project details.
- Mention measurable achievements.
"""