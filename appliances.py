
# Home Energy Monitor
# This class stores information about appliances

# Parent class
class Appliance:

    def __init__(self, name, power):
        self.__name = name
        self.__power = power

    def get_name(self):
        return self.__name

    def get_power(self):
        return self.__power

    # Calculate daily energy consumption
    def calculate_energy(self, hours):
        energy = (self.__power * hours) / 1000
        return energy

    def display_info(self):
        print("Appliance:", self.__name)
        print("Power rating:", self.__power, "watts")


# Child class for refrigerators
class Refrigerators(Appliance):

    def display_info(self):
        print("Refrigerator Information")
        super().display_info()


# Child class for air conditioners
class AirConditioner(Appliance):

    def display_info(self):
        print("Air Conditioner Information")
        super().display_info()


# Creating appliance objects
fridge = Appliance("Refrigerator", 150)
fridge.display_info()

print("--------------------")

fridge2 = Refrigerators("Samsung", 200)
fridge2.display_info()

print("--------------------")

ac = AirConditioner("LG", 1200)
ac.display_info()

print("--------------------")

# Display daily energy consumption
print("DAILY ENERGY CONSUMPTION")

fridge_energy = fridge2.calculate_energy(5)
ac_energy = ac.calculate_energy(5)

print("Samsung refrigerator:", fridge_energy, "kWh")
print("LG air conditioner:", ac_energy, "kWh")

