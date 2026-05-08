from datetime import datetime

class Task:
    def __init__(self, task_id, title, description, category="General", priority="Medium", due_date=None, completed=False):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"], data["title"], data["description"],
            data.get("category", "General"), data.get("priority", "Medium"),
            data.get("due_date"), data.get("completed", False)
        )
