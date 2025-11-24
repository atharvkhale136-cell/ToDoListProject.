from src.storage import Storage
from src.validator import Validator
import uuid

# honestly this just keeps all the task stuff in one place
class TaskManager:

    def __init__(self):
        # i hope this path works lol
        self.s = Storage("data/tasks.json")

    def add_task(self, title):
        # idk just checking if title looks ok
        if not Validator.validate_title(title):
            print("umm give a real task name pls")
            return

        # making a small id for task
        t = {
            "id": str(uuid.uuid4())[:5],  # shorter ID
            "title": title.strip(),
            "completed": False
        }

        all_tasks = self.s.load()
        all_tasks.append(t)
        self.s.save(all_tasks)

        print("added:", t["title"])

    def display_tasks(self):
        ts = self.s.load()

        if not ts:
            print("nothing here yet...")
            return

        print("\nYour tasks:")
        for x in ts:
            st = "done" if x["completed"] else "not done"
            print(f"{x['id']}  |  {x['title']}  |  {st}")

    def complete_task(self, task_id):
        ts = self.s.load()

        found = False
        for x in ts:
            if x["id"] == task_id:
                x["completed"] = True
                found = True
                break

        if found:
            self.s.save(ts)
            print("task completed (nice!)")
        else:
            print("couldn't find that id")

    def delete_task(self, task_id):
        ts = self.s.load()

        # i hope this works lol
        newlist = []
        for x in ts:
            if x["id"] != task_id:
                newlist.append(x)

        if len(newlist) == len(ts):
            print("id not found so nothing deleted")
            return

        self.s.save(newlist)
        print("task removed")
