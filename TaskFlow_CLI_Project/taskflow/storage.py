import json
import os
from .models import Task

class StorageHandler:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def save_tasks(self, tasks):
        with open(self.filename, 'w') as f:
            json.dump([t.to_dict() for t in tasks], f, indent=4)

    def load_tasks(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                return [Task.from_dict(t) for t in data]
        except (json.JSONDecodeError, KeyError):
            return []
