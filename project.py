from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, model, rate_per_day):
        self._brand = brand              
        self._model = model
        self._rate_per_day = rate_per_day

    @abstractmethod
    def calculate_rent(self, days):
        pass

    def get_info(self):
        return f"{self._brand} {self._model} - Rate: {self._rate_per_day}/day"


class Car(Vehicle):
    def __init__(self, brand, model, rate_per_day, seats):
        super().__init__(brand, model, rate_per_day)
        self.seats = seats

    
    def calculate_rent(self, days):
        return self._rate_per_day * days


class Bike(Vehicle):
    def __init__(self, brand, model, rate_per_day, engine_cc):
        super().__init__(brand, model, rate_per_day)
        self.engine_cc = engine_cc

    def calculate_rent(self, days):
        discount = 0.9 if days > 5 else 1
        return self._rate_per_day * days * discount

class Customer:
    def __init__(self, name):
        self.__name = name  
        self.__balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

    def get_name(self):
        return self.__name

    def deduct(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

class RentalSystem:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def show_vehicles(self):
        for i, v in enumerate(self.vehicles):
            print(f"{i}. {v.get_info()}")

    def rent_vehicle(self, customer, vehicle_index, days):
        vehicle = self.vehicles[vehicle_index]
        cost = vehicle.calculate_rent(days)

        print(f"\nRental Cost: {cost}")

        if customer.deduct(cost):
            print(f"{customer.get_name()} successfully rented {vehicle.get_info()}")
        else:
            print("Insufficient balance!")


if __name__ == "__main__":
    
    system = RentalSystem()

    # Add vehicles
    system.add_vehicle(Car("Toyota", "Corolla", 50, 5))
    system.add_vehicle(Bike("Yamaha", "R15", 20, 150))

    # Create customer
    customer = Customer("Faisal")
    customer.deposit(500)

    # Show vehicles
    system.show_vehicles()

    # Rent vehicle
    system.rent_vehicle(customer, 0, 5)

    print("Remaining Balance:", customer.get_balance())