while True:
    print("================================")
    print(" CHEMICAL ENGINEERING CALCULATOR")
    print("================================")

    print("Welcome to my project!")
    print("1. Unit Converter")
    print("2. Mole Calculator")
    print("3. Gas Law Calculator")
    print("4. Material Balance Calculator")
    print("5. Formula Library")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print("UNIT CONVERTER")
        print("1. Kilogram to Gram")
        print("2. Gram to Kilogram")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")

        unit_choice = input("Enter your choice: ")

        if unit_choice == "1":
            kg = float(input("Enter weight in kg: "))
            print("Weight in grams:", kg * 1000)

        elif unit_choice == "2":
            gram = float(input("Enter weight in grams: "))
            print("Weight in kg:", gram / 1000)

        elif unit_choice == "3":
            celsius = float(input("Enter temperature in Celsius: "))
            print("Temperature in Kelvin:", celsius + 273.15)

        elif unit_choice == "4":
            kelvin = float(input("Enter temperature in Kelvin: "))
            print("Temperature in Celsius:", kelvin - 273.15)

        else:
            print("Invalid choice!")

    elif choice == "2":
        mass = float(input("Enter mass in grams: "))
        molar_mass = float(input("Enter molar mass: "))

        if molar_mass > 0:
            moles = mass / molar_mass
            print("Number of moles:", moles)
        else:
            print("Molar mass must be greater than zero")

    elif choice == "3":
        print("1. Boyle's Law")
        print("2. Charles's Law")
        print("3. Gay-Lussac's Law")

        gas_choice = input("Enter your choice: ")

        if gas_choice == "1":
            p1 = float(input("Enter initial pressure: "))
            v1 = float(input("Enter initial volume: "))
            v2 = float(input("Enter final volume: "))

            if v2 > 0:
                print("Final pressure:", (p1 * v1) / v2)
            else:
                print("Volume must be greater than zero")

        elif gas_choice == "2":
            v1 = float(input("Enter initial volume: "))
            t1 = float(input("Enter initial temperature in Kelvin: "))
            t2 = float(input("Enter final temperature in Kelvin: "))

            if t1 > 0:
                print("Final volume:", (v1 * t2) / t1)
            else:
                print("Temperature must be greater than zero")

        elif gas_choice == "3":
            p1 = float(input("Enter initial pressure: "))
            t1 = float(input("Enter initial temperature in Kelvin: "))
            t2 = float(input("Enter final temperature in Kelvin: "))

            if t1 > 0:
                print("Final pressure:", (p1 * t2) / t1)
            else:
                print("Temperature must be greater than zero")

        else:
            print("Invalid gas law choice!")

    elif choice == "4":
        print("MATERIAL BALANCE CALCULATOR")

        feed = float(input("Enter feed mass in kg: "))
        product = float(input("Enter product mass in kg: "))

        if feed >= product and feed >= 0 and product >= 0:
            waste = feed - product
            print("Waste mass:", waste, "kg")
        else:
            print("Invalid mass values!")

    elif choice == "5":
        print("CHEMICAL ENGINEERING FORMULA LIBRARY")
        print("1. Density = Mass / Volume")
        print("2. Moles = Mass / Molar Mass")
        print("3. Pressure = Force / Area")
        print("4. Flow Rate = Volume / Time")
        print("5. Boyle's Law: P1V1 = P2V2")
        print("6. Ideal Gas Law: PV = nRT")

    elif choice == "6":
        print("Thank you for using my project!")
        break

    else:
        print("Invalid choice! Please try again.")

    input("Press Enter to return to the main menu...")