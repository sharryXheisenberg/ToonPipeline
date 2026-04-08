import json
import requests
from pathlib import Path
from typing import Any
from .utils import logger

def load_from_file(path: str | Path) -> Any:
    path = Path(path)
    logger.info(f"Loading JSON from file: {path}")
    if path.suffix == ".jsonl":
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return json.loads(path.read_text())

def load_from_api(url: str, method: str = "GET", headers: dict = None, json_data: dict = None) -> Any:
    logger.info(f"Fetching JSON from API: {url} [{method}]")
    resp = requests.request(method, url, headers=headers or {}, json=json_data, timeout=30)
    resp.raise_for_status()
    return resp.json()

def load_from_stdin() -> Any:
    import sys
    logger.info("Reading JSON from stdin (pipeline mode)")
    return json.loads(sys.stdin.read())