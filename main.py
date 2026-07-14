import csv
import os


# ============================================================
# Task class: model for each task
# ============================================================
class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority

    def to_list(self):
        """Convert task to a list for CSV storage"""
        return [self.name, self.description, self.priority]

    def __str__(self):
        """Nice display of the task"""
        return f"[Task] {self.name} | Priority: {self.priority}\n   Description: {self.description}"


# ============================================================
# ToDoList class: manage the list of tasks
# ============================================================
class ToDoList:
    def __init__(self, filename="tasks.csv"):
        self.filename = filename
        self.tasks = []
        self.load_from_file()  # auto-load on start

    def add_task(self, task):
        self.tasks.append(task)
        print(f"[OK] Task '{task.name}' added.")
        self.save_to_file()

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"[DELETED] Task '{removed.name}' removed.")
            self.save_to_file()
        else:
            print("[ERROR] Invalid number.")

    def show_tasks(self):
        if not self.tasks:
            print("[EMPTY] The task list is empty.")
            return
        print("\n===== TASK LIST =====")
        for i, task in enumerate(self.tasks):
            print(f"[{i}] {task}")
        print("=====================\n")

    def save_to_file(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "description", "priority"])  # header
            for task in self.tasks:
                writer.writerow(task.to_list())

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return  # if file doesn't exist, do nothing
        with open(self.filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header
            for row in reader:
                if len(row) == 3:
                    self.tasks.append(Task(row[0], row[1], row[2]))


# ============================================================
# main function: text menu
# ============================================================
def main():
    todo = ToDoList()

    while True:
        print("""
========================================
            TO-DO LIST MANAGER
========================================
 1. Add task
 2. Remove task
 3. Show tasks
 4. Exit
========================================
""")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Task name: ")
            description = input("Description: ")
            priority = input("Priority (high/medium/low): ")
            todo.add_task(Task(name, description, priority))

        elif choice == "2":
            todo.show_tasks()
            if todo.tasks:
                try:
                    index = int(input("Task number to remove: "))
                    todo.remove_task(index)
                except ValueError:
                    print("[ERROR] Please enter a number.")

        elif choice == "3":
            todo.show_tasks()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("[ERROR] Invalid option.")


# ============================================================
# program entry point
# ============================================================
if __name__ == "__main__":
    main()