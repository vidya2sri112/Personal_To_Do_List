import json

# Define a Task class to represent individual tasks
class Task:
    def __init__(self, title, description, category):
        # Initialize a task with title, description, and category
        self.title = title
        self.description = description
        self.category = category
        self.completed = False  # Task is incomplete by default

    # Method to mark the task as completed
    def mark_completed(self):
        self.completed = True

    # Convert task data into a dictionary for saving to a file
    def dict(self):
        return {
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'completed': self.completed
        }

    # Method to compare two tasks based on their title, description, and category (ignoring case)
    def __eq__(self, other):
        return (
            self.title.lower() == other.title.lower() and
            self.description.lower() == other.description.lower() and
            self.category.lower() == other.category.lower()
        )

# Function to save tasks to a JSON file
def save_tasks(tasks):
    with open('tasks.json', 'w') as f:
        # Write the list of tasks as dictionaries to the file
        json.dump([task.dict() for task in tasks], f)

# Function to load tasks from the JSON file
def load_tasks():
    try:
        with open('tasks.json', 'r') as f:
            data = json.load(f)  # Read the task data from file
            tasks = []
            # Convert each task dictionary back into a Task object
            for task_data in data:
                task = Task(task_data['title'], task_data['description'], task_data['category'])
                task.completed = task_data['completed']  # Set task completion status
                tasks.append(task)
            return tasks
    except FileNotFoundError:
        # If the file doesn't exist, return an empty task list
        return []

# Main function to run the application
def main():
    tasks = load_tasks()  # Load existing tasks from file

    while True:
        # Display menu options to the user
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Edit Task")
        print("6. Exit")
        choice = input("Choose an option: ")

        # Option 1: Add a new task
        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            category = input("Enter task category: ")
            task = Task(title, description, category)
            if task not in tasks:
                tasks.append(task)  # Add the task if it doesn't already exist
                save_tasks(tasks)  # Save updated task list
                print("Task added successfully!")
            else:
                print("Task already exists!")

        # Option 2: View all tasks with their completion status
        elif choice == '2':
            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task.completed else "Not Completed"
                # Display each task with its title, description, category, and status
                print(f"{i}. {task.title} - {task.description} - {task.category} - {status}")

        # Option 3: Mark a task as completed
        elif choice == '3':
            task_id = int(input("Enter the task number to mark as completed: ")) - 1
            if task_id < len(tasks):
                tasks[task_id].mark_completed()  # Mark the selected task as completed
                save_tasks(tasks)  # Save updated task list
                print("Task marked as completed successfully!")
            else:
                print("Invalid task number!")

        # Option 4: Delete a task
        elif choice == '4':
            task_id = int(input("Enter the task number to delete: ")) - 1
            if task_id < len(tasks):
                confirm = input("Are you sure you want to delete this task? (y/n): ")
                if confirm.lower() == 'y':
                    del tasks[task_id]  # Remove the selected task
                    save_tasks(tasks)  # Save updated task list
                    print("Task deleted successfully!")
                else:
                    print("Task deletion cancelled!")
            else:
                print("Invalid task number!")

        # Option 5: Edit a task's details
        elif choice == '5':
            task_id = int(input("Enter the task number to edit: ")) - 1
            if task_id < len(tasks):
                # Update the selected task's title, description, and category
                title = input("Enter new task title: ")
                description = input("Enter new task description: ")
                category = input("Enter new task category: ")
                tasks[task_id].title = title
                tasks[task_id].description = description
                tasks[task_id].category = category
                save_tasks(tasks)  # Save updated task list
                print("Task edited successfully!")
            else:
                print("Invalid task number!")

        # Option 6: Exit the application
        elif choice == '6':
            save_tasks(tasks)  # Save tasks before exiting
            break

# Entry point for the program
if __name__ == "__main__":
    main()  # Run the main function
