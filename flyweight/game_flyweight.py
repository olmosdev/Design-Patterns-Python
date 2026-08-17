from abc import ABC, abstractmethod

class TypeCar(ABC):
    @abstractmethod
    def print(self, x, y):
        pass

class TypeCarCommon(TypeCar):
    def __init__(self, name, color, model):
        self.name = name
        self.color = color
        self.model = model

    def print(self, x, y):
        print(f"Car {self.name} of color {self.color} and model {self.model} at position ({x}, {y})")

class CarFactory:
    def __init__(self):
        self.__types_car = {}

    def get(self, name, color, model) -> TypeCar:

        key = (name, color, model)

        if key not in self.__types_car:
            print(f"car created {name} {color} {model}")
            self.__types_car[key] = TypeCarCommon(name, color, model)

        return self.__types_car[key]

class Car:
    def __init__(self, x, y, type_car: TypeCar):
        self.x = x
        self.y = y
        self.__type_car = type_car

    def print(self):
        self.__type_car.print(self.x, self.y)

class Game:
    def __init__(self):
        self.__cars = []
        self.__car_factory = CarFactory()

    def add_car(self, x, y, name, color, model):
        type_car = self.__car_factory.get(name, color, model)
        car = Car(x, y, type_car)
        self.__cars.append(car)

    def print(self):
        for car in self.__cars:
            car.print()

game = Game()
game.add_car(100, 15, "Truck", "White", "Double Cargo")
game.add_car(200, 80, "Truck", "White", "Double Cargo")
game.add_car(50, 15, "Car", "Black", "2 Doors")
game.add_car(500, 60, "Car", "Black", "2 Doors")

game.print()




