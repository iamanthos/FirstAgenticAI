import json


def parse_json(text: str):

    text = text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")

    return json.loads(text)