registration = input("Are you done with the registration? ")

if registration == "Yes":

    clearance = input("Do you have clearance from the clinic? ")

    if clearance == "Yes":

        grade = int(input("What is your Grade Level? "))
        section = input("What is your section? ")

        if grade == 7:

            if section == "Emerald":
                print("Welcome to Green Hornets!")

            elif section == "Ruby":
                print("Welcome to Yellow Tigers!")

            else:
                print("Please input a valid section.")

        elif grade == 8 or grade == 9:

            if section == "Emerald":
                print("Welcome to Red Bulldogs!")

            elif section == "Ruby":
                print("Welcome to Blue Bears!")

            else:
                print("Please input a valid section.")

        elif grade == 10:

            if section == "Emerald":
                print("Welcome to Green Hornets!")

            elif section == "Ruby":
                print("Welcome to Yellow Tigers!")

            else:
                print("Please input a valid section.")

        else:
            print("Invalid grade level.")

    else:
        print("Please secure a clinic clearance.")

else:
    print("Please register first.")
