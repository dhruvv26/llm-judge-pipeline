import json
import re


def parse_response(text: str):
    """
    Robustly parse LLM JSON output.

    Handles:
    - Plain JSON
    - ```json fenced blocks
    - Extra explanations before/after JSON
    """

    if not text:
        return {
            "winner": "Invalid",
            "summary": "Empty response."
        }

    text = text.strip()

    # Remove markdown fences
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        return json.loads(text)

    except Exception:

        match = re.search(r"\{.*\}", text, re.DOTALL)

        if match:
            try:
                return json.loads(match.group())
            except Exception:
                pass

    return {
        "winner": "Invalid",
        "summary": "Unable to parse JSON response."
    }