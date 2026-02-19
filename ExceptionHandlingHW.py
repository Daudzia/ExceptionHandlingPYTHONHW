def check_age():
    try:
        age = int(input("Enter your age: "))
        if age <= 0:
            print("Error: Age must be a positive number.")
        else:
            print("Age entered successfully!")
            if age % 2 == 0:
                print("Your age is an Even number.")
            else:
                print("Your age is an Odd number.")
    except ValueError:
        print("Error: That is not a valid number. Please enter digits only.")
check_age()