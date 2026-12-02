from appliances import Appliance, Refrigerator, AirConditioner
# Home Energy Monitor
# Main program

def display_menu():
    print("\n=============================")
    print("     HOME ENERGY MONITOR")
    print("================================")
    print("1. Add an appliance")
    print("2. View all appliances")
    print("3. Update an appliance")
    print("4. Search for an appliance")
    print("5. Calculate energy consumption")
    print("6. Calculate electricity cost")
    print("7. Save appliance data")
    print("8. Exit")
    print("====================================")


def main():
    appliances = []

    while True:
        display_menu()

        choice = input("Enter your choice (1-8):")

        if choice == "1":
            print ("Add an appliance selected.")

        elif choice == "2":
            print ("View all apliances selected.")
            
        elif choice == "3":
            print ("Update an appliance selected.")
            
        elif choice == "4":
            print ("Search for an appliance selected")

        elif choice == "5":
            print ("Calculate energy consumption selected")
            
        elif choice == "6":
            print ("Calculate electricity cost selected.")
            
        elif choice == "7":
            print ("Save appliance data selected.")
            
        elif choice == "8":
            print("Thank you for using Home Energy Monitor!")
            break
            
        else:
            print("Invalid choice. Please eneter a number between 1 and 8.")
            
            
if __name__=="__main__":
    main()  