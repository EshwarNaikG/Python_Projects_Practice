tasks = []

def add_task(task):
    tasks.append(task)

def view_tasks():
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def remove_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

while True:
    print("\n1.Add 2.View 3.Remove 4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_task(input("Enter task: "))
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task(int(input("Enter index: ")) - 1)
    elif choice == "4":
        break