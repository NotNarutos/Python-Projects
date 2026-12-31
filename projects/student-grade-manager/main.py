import csv

FILE_NAME = "students.csv"
FIELDS = ["name", "marks"]


def load_students():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def main():
    students = load_students()

    while True:
        print("\n=== Student Grade Manager ===")
        print("1. Add student marks\n2. View results\n3. Search student\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Student name: ").strip()
            try:
                marks = float(input("Marks out of 100: "))
                if not name or marks < 0 or marks > 100:
                    print("Enter a name and marks between 0 and 100.")
                    continue
            except ValueError:
                print("Enter marks as a number.")
                continue

            students.append({"name": name, "marks": str(marks)})
            save_students(students)
            print("Result saved.")
        elif choice == "2":
            if not students:
                print("No student results saved.")
            for student in students:
                print(student["name"], "-", student["marks"], "/ 100")
            if students:
                average = sum(float(student["marks"]) for student in students) / len(students)
                print("Class average:", round(average, 2))
        elif choice == "3":
            search_name = input("Name to search: ").strip().lower()
            matches = [student for student in students if search_name in student["name"].lower()]
            if matches:
                for student in matches:
                    print(student["name"], "-", student["marks"], "/ 100")
            else:
                print("Student not found.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
