import csv

FILE_NAME = "contacts.csv"
FIELDS = ["name", "phone", "email"]


def load_contacts():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


def save_contacts(contacts):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(contacts)


def main():
    contacts = load_contacts()

    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact\n2. View contacts\n3. Search contact\n4. Delete contact\n5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email: ").strip()
            if name and phone:
                contacts.append({"name": name, "phone": phone, "email": email})
                save_contacts(contacts)
                print("Contact saved.")
            else:
                print("Name and phone are required.")
        elif choice == "2":
            if not contacts:
                print("No contacts saved.")
            for contact in contacts:
                print(contact["name"], "|", contact["phone"], "|", contact["email"])
        elif choice == "3":
            search_name = input("Name to search: ").strip().lower()
            found = False
            for contact in contacts:
                if search_name in contact["name"].lower():
                    print(contact["name"], "|", contact["phone"], "|", contact["email"])
                    found = True
            if not found:
                print("No matching contact found.")
        elif choice == "4":
            delete_name = input("Exact name to delete: ").strip().lower()
            old_count = len(contacts)
            contacts = [contact for contact in contacts if contact["name"].lower() != delete_name]
            if len(contacts) < old_count:
                save_contacts(contacts)
                print("Contact deleted.")
            else:
                print("Contact not found.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
