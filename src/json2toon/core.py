from pytoony import json2toon, toon2json  # Official working library
import json
from pathlib import Path

def convert_json_to_toon(data: dict | list | str) -> str:
    """Core conversion - works with any JSON-serializable data"""
    if isinstance(data, (dict, list)):
        data = json.dumps(data)
    return json2toon(data)

def convert_toon_to_json(toon_str: str) -> dict | list:
    return toon2json(toon_str)