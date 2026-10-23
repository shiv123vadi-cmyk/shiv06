def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factoriyal(n -1)



def statistics(data):
    return min(data), max(data), sum(data) / lan(data)


data = []

while True:
    print("\n. input Data")
    print("2. Display Data summary")
    print("3. Calculate Factorial")
    print("4. Filter Data ")
    print("5. Short Data")
    print("6. Display dataset statistics")
    print("7. Exit")

    ch = int(input("Enter Your Choice : "))

    if ch == 1:
        data = list(map(int, input("Enter numbers:  ").split()))
        print("Data stored successfulully!")

    elif ch == 2:
        print("Total elements:", len(data))
        print("Minimum:", min(data))
        print("Maximum:", max(data))
        print("Sum:", sum(data))
        print("Average:", round(sum(data) / len(data), 2))

    elif ch == 3:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == 4:
        t = int(input("Enter threshold: "))
        result = list(filter(lambda x: x >= t, data))
        print("Filtered Data:", result)

    elif ch == 5:
        print("1. Ascending")
        print("2. Descending")
        s = int(input("Enter choice: "))

        if s == 1:
            print(sorted(data))
        elif s == 2:
            print(sorted(data, reverse=True))

    elif ch == 6:
        a, b, c, d = statistics(data)
        print("Minimum:", a)
        print("Maximum:", b)
        print("Sum:", c)
        print("Average:", round(d, 2))

    elif ch == 7:
        print("Thank you! Goodbye!")
        break

    else:
        print("Invalid choice")                    