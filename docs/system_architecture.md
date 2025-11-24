# System Architecture Diagram

```mermaid
flowchart TD
    User --> MainApp[main.py - Menu & User Input]

    MainApp --> TaskManager[task_manager.py]
    TaskManager --> Storage[storage.py - JSON File Handler]
    TaskManager --> Validator[validator.py - Input Checker]

    Storage --> JSONFile["tasks.json (Data Storage)"]
