FILE_NAME = "tasks.txt"


def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks):
    if not tasks:
        print("Your list is empty.")
        return

    for number, task in enumerate(tasks, start=1):
        print(str(number) + ".", task)


def main():
    tasks = load_tasks()

    while True:
        print("\n=== To-Do List ===")
        print("1. View tasks\n2. Add task\n3. Remove task\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            task = input("Enter a task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number to remove: "))
                if 1 <= number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    save_tasks(tasks)
                    print("Removed:", removed)
                else:
                    print("That task number does not exist.")
            except ValueError:
                print("Enter a valid whole number.")
        elif choice == "4":
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
