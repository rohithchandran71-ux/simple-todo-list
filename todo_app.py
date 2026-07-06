# Simple To-Do List Application

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

def main():
    tasks = ["Learn GitHub", "Complete Internship Form"]
    
    while True:
        show_menu()
        choice = input("\nChoose an option (1-4): ")
        
        if choice == '1':
            if not tasks:
                print("\nYour to-do list is empty!")
            else:
                print("\nYOUR TASKS:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
        elif choice == '2':
            new_task = input("\nEnter the task: ")
            tasks.append(new_task)
            print(f"'{new_task}' added successfully!")
        elif choice == '3':
            if not tasks:
                print("\nNo tasks to delete.")
            else:
                print("\nYOUR TASKS:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
                try:
                    task_num = int(input("\nEnter the number of the task to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"'{removed}' deleted successfully!")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")
        elif choice == '4':
            print("\nGoodbye! Have a productive day.")
            break
        else:
            print("Invalid choice. Please choose between 1 and 4.")

if __name__ == "__main__":
    main()