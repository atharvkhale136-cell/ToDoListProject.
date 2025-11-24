usecaseDiagram
    actor User

    User --> (Add Task)
    User --> (View Tasks)
    User --> (Complete Task)
    User --> (Delete Task)

    (Add Task) --> (Validate Input)
    (All Operations) --> (Update JSON Storage)
