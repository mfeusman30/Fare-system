# CS3 Pair Assessment: Fare System
# Authors: Mikayeel Faris E. Usman, Jeremiah J. Napoles
# Section: 9-Sodium
from abc import ABC, abstractmethod
class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
    
    def get_plate_number(self):
        return self.__plate_number
    
    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number

    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity):
        if capacity <= 0:
            print("Invalid Capacity")
        else:
            self.__capacity = capacity
            
    @abstractmethod
    def compute_fare(self, distance_km):
        pass
    
    @abstractmethod
    def describe(self):
        pass

# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):

    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self.__route = route

    def get_route(self):
        return self.__route
    
    def set_route(self, route):
        self.__route = route

    def compute_fare(self, distance_km):
        base_fare = 13
        fare_per_km = 1.80

        if distance_km <= 4:
            return base_fare
        else:
            return base_fare + (distance_km - 4) * fare_per_km

    def describe(self):
        return f"Jeepney {self.get_plate_number()} with capacity {self.get_capacity()} on route {self.__route}."
    
# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay
    
    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        base_fare = 20
        fare_per_km = 5

        if distance_km <= 2:
            return base_fare
        else:
            return base_fare + (distance_km - 2) * fare_per_km

    def describe(self):
        return f"Tricycle {self.get_plate_number()} with capacity {self.get_capacity()} in {self.__barangay}."
    
        
# ===== Test code (Part 6 only) =====
