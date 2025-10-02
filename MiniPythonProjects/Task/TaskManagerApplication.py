from datetime import datetime

class Task:
    def __init__(self, title, description, due_date, priority, status):
        self.title = title
        self.description = description
        self.due_date = datetime.strptime(due_date, "%Y-%m-%d")
        self.priority = priority
        self.status = status
    
    def __str__(self):
        return (f"Title: {self.title}\n"
                f"Descriptio: {self.description}\n"
                f"Due date: {self.due_date.strftime('%Y-%m-%d')}\n"
                f"Priority: {self.priority}\n"
                f"Status: {self.status}")
    
    def update_task(self, title=None, description=None, due_date=None, priority=None, status=None):
        if title:
            self.title = title
        if description:
            self.description = description
        if due_date:
            self.due_date = due_date
        if priority:
            self.priority = priority
        if status:
            self.status = status

class TaskManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append(task)
        print("Task added successfully.")
    
    def edit_task(self, index, title=None, description=None, due_date=None, priority=None, status=None):
        if 0 <= index < len(self.tasks):
            self.tasks[index].update_task(self.tasks, title, description, due_date, priority, status)
            print("Task updated successfully.")
        else:
            print("Invalid task index.")
    
    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            print("Task deleted successfully.")
        else:
            print("Invalid task index.")
    
    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            for idx, task in enumerate(self.tasks, 1):
                print(f"Task{idx}:")
                print(task)

def display_menu():
    print("\nWelcome to task managment system.")
    print("Here are the choices: ")
    print("1. Add task.")
    print("2. Edit task.")
    print("3. Delete task.")
    print("4. View tasks.")
    print("5. Exit.")

def main():
    task_manager = TaskManager()
    while True:
        display_menu()
        
        option = input("Enter your option: ").strip()
        
        if option == "1":
            title = input("Enter task title: ").strip().title()
            description = input("Enter task description: ").strip().title()
            due_date = input("Enter due date (YYYY-MM-DD): ").strip().title()
            priority = input("Enter priority: ").strip().title()
            status = input("Enter status: ").strip().title()
            task = Task(title, description, due_date, priority, status)
            task_manager.add_task(task)
        
        elif option == "2":
            task_manager.view_tasks()
            idx = int(input("Enter task number to edit.")) - 1
            title = input("Enter task title (Leave blank to keep the same): ").strip().title()
            description = input("Enter task description (Leave blank to keep the same): ").strip().title()
            due_date = input("Enter due date (YYYY-MM-DD) (Leave blank to keep the same): ").strip().title()
            priority = input("Enter priority (Leave blank to keep the same): ").strip().title()
            status = input("Enter status (Leave blank to keep the same): ").strip().title()
            task_manager.edit_task(idx, title, description, due_date, priority, status)
        
        elif option == "3":
            task_manager.view_tasks()
            idx = int(input("Enter task number to edit.")) - 1
            task_manager.delete_task(idx)
        
        elif option == "4":
            task_manager.view_tasks()
        
        elif option == "5":
            print("Exiting Task Manager.")
            break
        
        else:
            print("Invalid choice please follow the instructions.")

if __name__ == '__main__':
    main()
