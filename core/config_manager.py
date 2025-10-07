import json
import os

class ConfigManager:
    def __init__(self, path="config.json"):
        self.path = path

    def exists(self):
        return self.path in os.listdir()

    def load(self):
        try:
            with open(self.path, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    def save(self, data: dict):
        with open(self.path, "w") as f:
            json.dump(data, f)
