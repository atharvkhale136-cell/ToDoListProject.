flowchart TD
    A[Start Program] --> B[Show Menu]

    B --> C[User Chooses Option]

    C -->|1 Add Task| D[Ask for Title]
    D --> E[Validate Title]
    E -->|Valid| F[Save Task to JSON]
    E -->|Invalid| B

    C -->|2 View Tasks| G[Load & Display Tasks]

    C -->|3 Complete Task| H[Ask for Task ID]
    H --> I[Mark as Completed]

    C -->|4 Delete Task| J[Ask for Task ID]
    J --> K[Delete Task from JSON]

    C -->|5 Exit| L[End Program]

    F --> B
    G --> B
    I --> B
    K --> B
