import json
import os


class Storage:
    @staticmethod
    def load(filename, default):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
        if not os.path.exists(path):
            Storage.save(filename, default)
            return default
        try:
            with open(path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return default

    @staticmethod
    def save(filename, data):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
