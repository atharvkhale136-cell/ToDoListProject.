sequenceDiagram
    participant U as User
    participant M as main.py
    participant T as TaskManager
    participant V as Validator
    participant S as Storage

    U->>M: Select "Add Task"
    M->>T: add_task(title)
    T->>V: validate_title(title)
    V-->>T: validation result
    T->>S: load()
    S-->>T: task list
    T->>S: save(updated tasks)
    S-->>T: confirmation
    T-->>M: Task added
    M-->>U: Show success message
