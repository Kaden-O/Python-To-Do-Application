tasks = []

def show_menu():
    # Display the main menu options.
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")
    
    
def add_task():
    # Add a new task to the list.
    task = input("Enter a new task: ").strip()
    
    # If the user types nothing.
    if task == "":
        print("You cannot add an empty task.")
        return
    
    # Adds task to tasks list.
    tasks.append(task)
    print(f"Task added: {task}")

def view_tasks():
    # Display all tasks.
    
    # If tasks is empty.
    if not tasks:
        print("There are no tasks to view.")
        return
    
    # If tasks is not empty I use enumerate to give both a number and the task.
    print("\n--- YOUR TASKS ---")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")
    
    
def delete_task():
    # Delete a task by its number.
    
    # If there are no tasks to delete.
    if not tasks:
        print("There are no tasks to delete.")
        return
    
    view_tasks()
    
    try:
        # Choose task to delete.
        choice = int(input("Enter the task number to delete: "))
        
        # Checks if number is valid.
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            print(f"Task deleted: {removed}")
        else:
            print("Invalid task number.")
            
        # If an error happens.
    except ValueError:
        print("Please enter a valid number.")
    
    
def main():
    # Main loop of the program.
    print("Welcome to your To-Do List App!")
    
    while True:
        # Shows the menu.
        show_menu()
        
        try:
            # Ask the user what they want to do.
            choice = int(input("Choose an option: "))
            
            # Run the appropiate function.
            if choice == 1:
                add_task()
                
            elif choice == 2:
                view_tasks()
                
            elif choice == 3:
                delete_task()
                
            elif choice == 4:
                print("Goodbye!")
                break
            
            else:
                print("Invalid menu option. Please choose 1-4.")
         
        # If the user types something that's not a number.
        except ValueError:
            print("Please enter a number.")
            
        finally:
            print("\nReturning to menu...")

# Runs the program.
main()