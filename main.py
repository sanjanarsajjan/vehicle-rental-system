class Vehicle_rental_system:

    def __init__(self, vehicle_number, brand, rental_price=0):
        self.vehicle_number = vehicle_number
        self.brand = brand
        self.rental_price = rental_price

    def display(self):
        print("Vehicle Number:", self.vehicle_number)
        print("Brand:", self.brand)
        print("Rental Price per Day:", self.rental_price)


class Car(Vehicle_rental_system):

    def __init__(self, seats):
        super().__init__("", "")
        self.seats = seats

    def calculate_price(self):

        if self.seats <= 5:
            self.vehicle_number = "KA45CD1234"
            self.brand = "Citroen"
            self.rental_price = 1000

        elif self.seats <= 7:
            self.vehicle_number = "KA45ED5622"
            self.brand = "Innova"
            self.rental_price = 1500

    def display(self):
        super().display()
        print("Number of Seats:", self.seats)


class Bike(Vehicle_rental_system):

    def __init__(self, cc):
        super().__init__("", "")
        self.cc = cc

    def calculate_price(self):

        if self.cc <= 125:
            self.vehicle_number = "KA03EF3456"
            self.brand = "Honda"
            self.rental_price = 500

        elif self.cc <= 200:
            self.vehicle_number = "KA53GH4523"
            self.brand = "Yamaha"
            self.rental_price = 700

        elif self.cc <= 350:
            self.vehicle_number = "KA56SD8952"
            self.brand = "Passion Pro"
            self.rental_price = 900

        elif self.cc <= 500:
            self.vehicle_number = "KA17GH7562"
            self.brand = "Interceptor"
            self.rental_price = 1200

        else:
            self.vehicle_number = "KA03FE6789"
            self.brand = "Royal Enfield"
            self.rental_price = 1500

    def display(self):
        super().display()
        print("Engine Capacity:", self.cc, "CC")

print("----------------------------------------")
print("       VEHICLE RENTAL SYSTEM")
print("----------------------------------------")

vehicle_type = input("What vehicle do you need? (Car/Bike): ")


if vehicle_type.lower() == "car":

    seats = int(input("How many seats should the car have? "))
    days = int(input("How many days do you want to rent it? "))
    car = Car(seats)
    car.calculate_price()
    total_amount = car.rental_price * days

    print("\n----------------------------------------")
    print("             RENTAL DETAILS")
    print("----------------------------------------")

    print("Vehicle Type:", "Car")
    car.display()
    print("Rental Days:", days)
    print("Total Amount for", days, "days is", total_amount)

    print("----------------------------------------")


elif vehicle_type.lower() == "bike":

    cc = int(input("What is the engine capacity (CC)? "))
    days = int(input("How many days do you want to rent it? "))
    bike = Bike(cc)
    bike.calculate_price()
    total_amount = bike.rental_price * days

    print("\n----------------------------------------")
    print("             RENTAL DETAILS")
    print("----------------------------------------")

    print("Vehicle Type:", "Bike")
    bike.display()
    print("Rental Days:", days)
    print("Total Amount for", days, "days is", total_amount)

    print("----------------------------------------")

else:

    print("\nInvalid vehicle type!")
    print("Please choose either Car or Bike.")