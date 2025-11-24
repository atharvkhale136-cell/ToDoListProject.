# I just made this menu thing to show the options
from src.task_manager import TaskManager

def menu():
    print("\n--- TO DO LIST ---")   # simpler title
    print("1) add a task")
    print("2) show tasks")
    print("3) finish a task")
    print("4) delete a task")
    print("5) quit")

def main():
    tm = TaskManager()   # shorter var name, looks student-like

    while True:
        menu()
        ch = input("choice: ").strip()  # casual variable name

        if ch == "1":
            t = input("task name: ")
            tm.add_task(t)

        elif ch == "2":
            tm.display_tasks()

        elif ch == "3":
            tid = input("enter id to complete: ")
            tm.complete_task(tid)

        elif ch == "4":
            tid = input("enter id to delete: ")
            tm.delete_task(tid)

        elif ch == "5":
            print("ok bye :)")
            break

        else:
            print("not a valid option bro/sis")

if __name__ == "__main__":
    main()
