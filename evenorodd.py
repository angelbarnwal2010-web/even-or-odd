try:
    age = int(input("Enter your age: "))

    if age <= 0 or age > 120:
        print("Error: Please enter a valid age.")
    else:
        print("Age entered is correct.")

        if age % 2 == 0:
            print("The age is Even.")
        else:
            print("The age is Odd.")

except ValueError:
    print("Error: Age must be a number.")
