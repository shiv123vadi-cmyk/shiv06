import os
from datetime import datetime

while True:

    print("\nWelcome to Personal Journal Manager")
    print("1. Add New Entry")
    print("2. View All Entries")
    print("3. Search Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    ch = input("Enter your choice: ")

    if ch == "1":
        entry = input("Enter your journal entry: ")

        f = open("journal.txt", "a")
        f.write(str(datetime.now()) + "\n")
        f.write(entry + "\n\n")
        f.close()

        print("Entry added successfully!")

    elif ch == "2":
        try:
            f = open("journal.txt", "r")
            print(f.read())
            f.close()

        except FileNotFoundError:
            print("Journal file does not exist.")

    elif ch == "3":
        try:
            key = input("Enter keyword to search: ")

            f = open("journal.txt", "r")
            data = f.read()
            f.close()

            if key.lower() in data.lower():
                print("Entry Found!")
                print(data)
            else:
                print("Entry not found.")

        except FileNotFoundError:
            print("Journal file does not exist.")

    elif ch == "4":
        if os.path.exists("journal.txt"):
            ans = input("Are you sure? (yes/no): ")

            if ans.lower() == "yes":
                os.remove("journal.txt")
                print("All entries deleted!")
            else:
                print("Delete cancelled.")

        else:
            print("No entries to delete.")

    elif ch == "5":
        print("Thank you! Goodbye!")
        break

    else:
        print("Invalid option!")