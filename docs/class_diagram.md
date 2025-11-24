classDiagram
    class TaskManager {
        +add_task(title)
        +display_tasks()
        +complete_task(task_id)
        +delete_task(task_id)
    }

    class Storage {
        +load()
        +save(data)
    }

    class Validator {
        +validate_title(title)
    }

    TaskManager --> Storage
    TaskManager --> Validator
