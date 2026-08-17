from abc import ABC, abstractmethod

class Flyweight(ABC):
    @abstractmethod
    def print(self, size: int):
        pass

class ConcreateFlyweight(Flyweight):
    def __init__(self, character: str):
        self.__character = character # shared

    def print(self, size: int): # unshared
        print(f"Letter {self.__character} with size {size}")

class FlyweightFactory:
    def __init__(self):
        self.__characters = {}

    def get(self, character: str) -> Flyweight:
        if character not in self.__characters:
            print(f"Creating {character}")
            self.__characters[character] = ConcreateFlyweight(character)

        return self.__characters[character]

flyweight_factory = FlyweightFactory()

a1 = flyweight_factory.get("a")
a1.print(11)
a2 = flyweight_factory.get("a")
a2.print(15)
a3 = flyweight_factory.get("a")
a3.print(12)

b1 = flyweight_factory.get("b")
b1.print(40)

