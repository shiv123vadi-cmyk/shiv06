import datetime
import math
import random
import uuid
import time
import file_ops

while True:

    print("\n1. Date and Time")
    print("2. Mathematics")
    print("3. Random Data")
    print("4. UUID")
    print("5. File Operations")
    print("6. Module Attributes")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print("1. Current Date")
        print("2. Date Difference")
        print("3. Custom Date")
        print("4. Stopwatch")
        print("5. Timer")
        print("6. Back")

        x = int(input("Enter choice: "))

        if x == 1:
            print(datetime.datetime.now())

        elif x == 2:
            a = input("First date: ")
            b = input("Second date: ")
            d1 = datetime.date.fromisoformat(a)
            d2 = datetime.date.fromisoformat(b)
            print(abs((d2-d1).days), "days")

        elif x == 3:
            print(datetime.datetime.now().strftime("%d-%m-%Y"))

        elif x == 4:
            input("Start: Press Enter")
            a = time.time()
            input("Stop: Press Enter")
            print(time.time()-a, "seconds")

        elif x == 5:
            n = int(input("Enter seconds: "))
            while n > 0:
                print(n)
                time.sleep(1)
                n -= 1
            print("Time Over")

    elif ch == 2:
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area")
        print("5. Back")

        x = int(input("Enter choice: "))

        if x == 1:
            n = int(input("Enter number: "))
            print(math.factorial(n))

        elif x == 2:
            p = float(input("Principal: "))
            r = float(input("Rate: "))
            t = float(input("Time: "))
            print("CI =", p*(1+r/100)**t-p)

        elif x == 3:
            a = float(input("Enter angle: "))
            a = math.radians(a)
            print("Sin =", math.sin(a))
            print("Cos =", math.cos(a))
            print("Tan =", math.tan(a))

        elif x == 4:
            r = float(input("Enter radius: "))
            print("Circle Area =", math.pi*r*r)

    elif ch == 3:
        print("1. Random Number")
        print("2. Random List")
        print("3. Password")
        print("4. OTP")
        print("5. Back")

        x = int(input("Enter choice: "))

        if x == 1:
            print(random.randint(1,100))

        elif x == 2:
            print(random.sample(range(1,100),5))

        elif x == 3:
            print("Password:", random.randint(1000,9999))

        elif x == 4:
            print("OTP:", random.randint(100000,999999))

    elif ch == 4:
        print(uuid.uuid4())

    elif ch == 5:
        print("1. Create")
        print("2. Write")
        print("3. Read")
        print("4. Append")
        print("5. Back")

        x = int(input("Enter choice: "))

        if x == 1:
            file_ops.create()
        elif x == 2:
            file_ops.write()
        elif x == 3:
            file_ops.read()
        elif x == 4:
            file_ops.append()

    elif ch == 6:
        print(dir(math))

    elif ch == 7:
        print("Thank you!")
        break

    else:
        print("Wrong choice")