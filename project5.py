class Person:
    def _init_(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def _init_(self, name, age, emp_id, salary):
        super()._init_(name, age)
        self.emp_id = emp_id
        self.salary = salary

    def show_details(self):
        super().show_details()
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)


class Manager(Employee):
    def _init_(self, name, age, emp_id, salary, department):
        super()._init_(name, age, emp_id, salary)
        self.department = department

    def show_details(self):
        super().show_details()
        print("Department:", self.department)


# Main program
people = []

while True:
    print("\n--- Employee Management System ---")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        p = Person(name, age)
        people.append(p)

        print("Person created successfully!")

    elif choice == "2":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        e = Employee(name, age, emp_id, salary)
        people.append(e)

        print("Employee created successfully!")

    elif choice == "3":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        m = Manager(name, age, emp_id, salary, department)
        people.append(m)

        print("Manager created successfully!")

    elif choice == "4":
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        detail_choice = input("Enter your choice: ")

        if detail_choice == "1":
            for obj in people:
                if type(obj) == Person:
                    print("\nPerson Details:")
                    obj.show_details()

        elif detail_choice == "2":
            for obj in people:
                if type(obj) == Employee:
                    print("\nEmployee Details:")
                    obj.show_details()

        elif detail_choice == "3":
            for obj in people:
                if type(obj) == Manager:
                    print("\nManager Details:")
                    obj.show_details()

        else:
            print("Invalid choice!")

    elif choice == "5":
        print("Exiting the system.")
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")