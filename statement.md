## To-Do List Application — Project Statement

#1. Problem Statement
In everyday life, individuals often struggle to keep track of their tasks, deadlines, and priorities. Many people rely on memory or unorganized notes, which leads to forgotten tasks, missed deadlines, and reduced productivity. There is a need for a simple, efficient, and user-friendly system that helps users organize their daily activities effectively.  
This project addresses that need by providing a lightweight To-Do List application that allows users to create, manage, and track tasks with ease.

#2. Scope of the Project
The scope of this project includes the development of a command-line To-Do List application that enables users to:
- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Store tasks persistently using a JSON file

#3. Target Users
This To-Do List application is designed for:
- Students who need to track homework, assignments, and study tasks  
- Working professionals who manage daily responsibilities  
- Individuals seeking a simple tool to organize personal tasks  
- Anyone who prefers a lightweight task manager without complex interfaces

#4. High-Level Features
The application will include the following features:
1. *Add Task* – users can create new tasks with a descriptive title.
2. *View Tasks* – users can view all tasks along with their completion status.
3. *Mark Task as Completed* – users can update the status of any task.
4. *Delete Task* – users can remove a task from the list.
5. *Persistent Storage* – tasks are saved in a JSON file so data is retained across sessions.
6. *Input Validation* – ensures users cannot add invalid or empty tasks.

#5. Functional Requirements
1. The system must allow users to create tasks with unique IDs.
2. The system must display all tasks with their status (completed or pending).
3. The system must allow users to mark tasks as completed.
4. The system must allow users to delete tasks.
5. The system must save and load tasks using persistent JSON storage.

#6. Non-Functional Requirements
1. *Usability:*  
   The system must be simple to use, with clear menu options and readable outputs.

2. *Performance:*  
   The application should respond to user actions within one second.

3. *Reliability:*  
   Tasks must remain saved even if the program is closed, ensuring no loss of data.

4. *Maintainability:*  
   The system must use a modular code structure (Task Manager, Storage, Validator) to make future updates easier.

5. *Portability:*  
   The program must run on any system that supports Python 3.

#7. Project Constraints
- No external database (only JSON file storage)
- Command-line interface only
- Python standard library (no external packages required)


## 8. Summary
This To-Do List application serves as a simple, reliable, and efficient task-management system. It focuses on core task handling, clean code structure, and essential user operations while meeting all academic project requirements such as modularity, documentation, testing, and software design principles.