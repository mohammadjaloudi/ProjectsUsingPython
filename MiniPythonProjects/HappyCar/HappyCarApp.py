# Happy Car App

# Creating a class named Car to include Happy Car App methods
class Car:
    # Initializer method
    def __init__(self, name, fuel_level=100, status="Stopped"):
        self.name = name
        self.fuel_level = fuel_level
        self.status = status
    
    # Method to drive the car
    def drive_the_car(self) -> None:
        """
        Checks the fuel level.
        If the fuel level is 0, you can't drive the car.
        Otherwise, you can drive it.
        """
        if self.fuel_level == 0:
            print("No fuel to drive the car.")
            return
        
        self.fuel_level -= 10
        self.status = "Driving"
        print("The car is driving.")
    
    # Method to refuel the car by 10 units each time
    def refuel_the_car(self) -> None:
        """
        If the fuel level is 100, the car's fuel tank is full and you can't fill it further.
        Otherwise, you can refuel it.
        """
        if self.fuel_level == 100:
            print("The car is already full.")
            return
        
        self.fuel_level += 10
        self.status = "Stopped"
        print(f"The car's fuel level is now {self.fuel_level}.")
    
    # Method to check the car's status
    def check_car_status(self) -> None:
        """
        Prints the car's status (status and fuel level).
        """
        print(f"The car is {self.status}.")
        print(f"The car's fuel level is {self.fuel_level}.")
    
# Display the menu to give the user instructions
def display_menu():
    """
    Provides instructions to the user.
    """
    print("\nChoose your option:")
    print("1. Drive the car")
    print("2. Refuel the car")
    print("3. Check the car's status")
    print("4. Exit")

# Welcoming the user and asking for their car's name (model)
print("Welcome to Happy Cars!")
car_name = input("Enter your car's name: ")
# Instantiate the Car class to use its methods
car = Car(car_name)

# Use a while loop to ask for instructions
while True:
    # Displaying the instructions
    display_menu()
    
    # Ask the user for their choice
    option = input("Enter your option: ")
    
    # Handle user input
    match option:
        case "1":
            car.drive_the_car()
        case "2":
            car.refuel_the_car()
        case "3":
            car.check_car_status()
        case "4":
            print("Thanks for using the Happy Cars app!")
            break
        case _:
            print("Invalid choice!")
