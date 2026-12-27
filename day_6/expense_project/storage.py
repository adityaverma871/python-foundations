
import json
from pathlib import Path

FILE_PATH = Path(__file__).parent / "expenses.json"

def load_data():
    if FILE_PATH.exists():
        try:
            with open(FILE_PATH, "r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Invalid JSON file")

    return []

def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)