from .storage import StorageHandler
from .models import Task

class TaskManager:
    def __init__(self):
        self.storage = StorageHandler()
        self.tasks = self.storage.load_tasks()

    def add_task(self, title, description, category, priority, due_date):
        task_id = len(self.tasks) + 1
        new_task = Task(task_id, title, description, category, priority, due_date)
        self.tasks.append(new_task)
        self.storage.save_tasks(self.tasks)
        print(f"Task '{title}' added successfully!")

    def list_tasks(self, filter_status=None):
        filtered = self.tasks
        if filter_status is not None:
            filtered = [t for t in self.tasks if t.completed == filter_status]
        
        if not filtered:
            print("No tasks found.")
            return

        print(f"\n{'ID':<4} | {'Title':<20} | {'Priority':<10} | {'Status'}")
        print("-" * 50)
        for t in filtered:
            status = "Done" if t.completed else "Pending"
            print(f"{t.task_id:<4} | {t.title[:20]:<20} | {t.priority:<10} | {status}")

    def mark_completed(self, task_id):
        for t in self.tasks:
            if t.task_id == task_id:
                t.completed = True
                self.storage.save_tasks(self.tasks)
                print(f"Task {task_id} marked as complete.")
                return
        print("Task ID not found.")
