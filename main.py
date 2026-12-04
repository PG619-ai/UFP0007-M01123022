# Home Energy Monitor
# Main program

def display_menu():
    print("\n===================================")
    print("       HOME ENERGY MONITOR")
    print("===================================")
    print("1. Add an appliance")
    print("2. View all appliances")
    print("3. Update an appliance")
    print("4. Search for an appliance")
    print("5. Calculate energy consumption")
    print("6. Calculate electricity cost")
    print("7. Save appliance data")
    print("8. Exit")
    print("===================================")


def main():
    appliances = []

    while True:
        display_menu()

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            name = input("Enter appliance name: ")

            try:
                power = float(input("Enter power rating in watts: "))
                appliance = Appliance(name, power)
                appliances.append(appliance)
                print("Appliance added successfully!")

            except ValueError:
                print("Please enter a valid power rating.")

        elif choice == "2":
            if len(appliances) == 0:
                print("No appliances have been added.")

            else:
                for appliance in appliances:
                    appliance.display_info()

        elif choice == "3":
            print("Update feature coming next.")

        elif choice == "4":
            print("Search feature coming next.")

        elif choice == "5":
            print("Energy calculation coming next.")

        elif choice == "6":
            print("Electricity cost calculation coming next.")

        elif choice == "7":
            print("Save feature coming next.")

        elif choice == "8":
            print("Thank you for using Home Energy Monitor!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
# Store all appliances in a list
appliances = []

# Function to add an appliance
def add_appliance():
    print("\n---ADD APPLIANCE ---")
    print("1. Refrigerator")
    print("2. Air Conditioner")

    choice = input("Choose appliance type:")
    name = input("Enter appliance name:")

    try:
        power = float(input("Enter power rating (Watts):"))
        if power <= 0:
            print("Power must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid power rating.")
        return

    if choice == "1":
        appliance = Refrigerator(name, power)
    elif choice == "2":
        appliance = AirConditioner(name, power)
    else:
        print("Invalid choice.")
        return

    appliances.append(appliance)
    print("Appliance added successfully!")
    

    