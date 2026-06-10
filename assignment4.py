name = input("Enter your name: ")
age = int(input("Enter your age: "))
gender = input("Enter your gender (male/female): ").lower()

if age < 18 or age > 50:
    print("Not eligible for employment")

else:

    if gender == "male":

        if age < 25:
            print("Customer Care Department")

        elif age < 45:
            print("Engineering Department")

        else:
            print("Security Department")

    elif gender == "female":

        if age < 31:
            print("Customer Care Department")

        else:
            print("Admin Department")