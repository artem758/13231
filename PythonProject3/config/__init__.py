import json, os

def load_json(file):
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

def load_routes():
    return load_json(os.path.join(os.path.dirname(__file__), "routes.json"))