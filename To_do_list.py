import json
import os

FILENAME = "tasks.json"

# load task from file
def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME,"r")as f:
            return json.load(f)
    return []

# save tasks to file
def save_tasks(tasks):
    with open(FILENAME,"w") as f:
        json.dump(tasks,f,indent=4)

# show tasks
def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        print("To_Do_List:")
        for i, task in enumerate(tasks,start=1):
            status = "✅" if task["done"] else "❌"
            print(f"{i}. {task['title']} [{status }]")

# main program loop
def main():
    tasks = load_tasks()

    while True:
        print("To_Do_List:")
        print("1.Add Task")
        print("2.Remove Task")
        print("3.Mark Task As Done")
        print("4.Show Tasks")
        print("5.Exit")

        choice = input("Enter choice (1,2,3,4,5):")

        if choice == "1":
            title = input("Enter task title:")
            tasks.append({"title": title,"done":False})
            save_tasks(tasks)
            print("Task added successfully.")

        elif choice == "2":
            show_tasks(tasks)

            try:
                task_num = int(input('Enter task number to remove:'))
                tasks.pop(task_num - 1)
                save_tasks(tasks)
                print("Task removed successfully")

            except(ValueError,IndexError):
                print("Invalid task number!")
            
        elif choice == "3":
            show_tasks(tasks)

            try:
                task_num = int(input("Enter task number to mark as done:"))
                tasks[task_num - 1]["done"]=True
                save_tasks(tasks)
                print("Task marked as done successfully!")
            except(ValueError,IndexError):
                print("Invalid task number!")
        
        elif choice == "4":
            show_tasks(tasks)

        elif choice =="5":
            print("Exiting....")
            print("Good bye!")
            break

        else :
            print("Invalid choice! Try again")
if __name__ == "__main__":
    main()


            
        
            

    