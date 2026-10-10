students = {}

while True:
    print("\n1. Add Students")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    match ch:
        case 1:
            sid = input("Student ID: ")

            if sid in students:
                print("ID already exists!")
            else:
                name = input("Name: ")
                age = input("Age: ")
                grade = input("Grade: ")
                dob = input("Date of Birth: ")
                sub = input("Subjects: ")

                students[sid] = {
                    "Name": name,
                    "Age": age,
                    "Grade": grade,
                    "DOB": dob,
                    "Subjects": sub
                }

                print("Student added successfully!")

        case 2:
            for sid in students:
                print("ID:", sid, students[sid])

        case 3:
            sid = input("Enter ID to update: ")

            if sid in students:
                students[sid]["Name"] = input("Enter new name: ")
                print("Student updated successfully!")
            else:
                print("Student not found!")

        case 4:
            sid = input("Enter ID to delete: ")

            if sid in students:
                del students[sid]
                print("Student deleted successfully!")
            else:
                print("Student not found!")

        case 5:
            for sid in students:
                print(students[sid]["Subjects"])

        case 6:
            print("Thank you!")
            break

        case _:
            print("Invalid choice!")