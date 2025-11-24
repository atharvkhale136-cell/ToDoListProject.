from src.storage import Storage
from src.validator import Validator
import uuid

class TaskManager:
    """
    Handles the main task operations:
    adding tasks, showing them, completing them,
    and removing them.
    """

    def __init__(self):
        # Storage handles reading/writing tasks from the JSON file
        self.storage = Storage("data/tasks.json")

    def add_task(self, title):
        # Make sure the user gives a non-empty title
        if not Validator.validate_title(title):
            print("Please enter a valid task name.")
            return

        # Each task gets a short ID so it's easy to reference later
        task = {
            "id": str(uuid.uuid4())[:6],
            "title": title.strip(),
            "completed": False
        }

        tasks = self.storage.load()
        tasks.append(task)
        self.storage.save(tasks)

        print(f"Task added: {task['title']}")

    def display_tasks(self):
        tasks = self.storage.load()

        if not tasks:
            print("No tasks yet!")
            return

        print("\nYour Tasks:")
        print("-----------")
        for t in tasks:
            status = "Done" if t["completed"] else "Not Done"
            print(f"{t['id']} - {t['title']} ({status})")

    def complete_task(self, task_id):
        tasks = self.storage.load()

        for t in tasks:
            if t["id"] == task_id:
                t["completed"] = True
                self.storage.save(tasks)
                print("Task marked as completed.")
                return

        print("No task found with that ID.")

    def delete_task(self, task_id):
        tasks = self.storage.load()

        # Keep only tasks that don’t match the ID
        updated = [t for t in tasks if t["id"] != task_id]

        if len(updated) == len(tasks):
            print("No task found with that ID.")
            return

        self.storage.save(updated)
        print("Task deleted.")