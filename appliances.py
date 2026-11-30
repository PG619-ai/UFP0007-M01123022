# Home Energy Monitor
#This class stores information about appliances

class Appliance:

    def __init__(self, name, power):
        self.__name = name
        self.__power = power

    def get_name(self):
            return self.__name

    def get_power(self):
            return self.__power
            
    def display_info(self):
            print ("Appliance",self.__name)
            print ("Power rating:",self.__power,"watts")
            
#Creating an appliance object 
fridge =Appliance ("Refrigerator", 150)
            
fridge.display_info()

#Child class for refrigerators
class refrigerators (Appliance):

    def display_info (self):
        print("Refrigerator Information")
        super().display_info()


#Child class for air conditioners
class AirConditioner (Appliance):
    
    def display_info(self):
        print("Air Conditioner information:")
        super().display_info()

#Creating child class objects
fridge2 =refrigerators("Samsung", 200)
fridge2.display_info()

ac=AirConditioner("LG",1200)
ac.display_info()