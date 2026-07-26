from abc import ABC, abstractmethod


class SaleComponent(ABC):

    @abstractmethod
    def get_total(self):
        pass

    @abstractmethod
    def details(self, space=0):
        pass


class Product(SaleComponent):

    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    def get_total(self):
        return self.__price

    def details(self, space = 0):
        print(" " * space + f"- Product: {self.__name}, Price: ${self.get_total()}")


class Package(SaleComponent):
    def __init__(self, name):
        self.__name = name
        self.__products: list[SaleComponent] = []

    def add(self, product: SaleComponent):
        self.__products.append(product)

    def remove(self, product: SaleComponent) :
        self.__products.remove(product)

    def get_total(self):
        total = 0
        for product in self.__products:
            total += product.get_total()
        return total

    def details(self, space=0):
        print(" " * space + f"+ Package: {self.__name}, Total Price: ${self.get_total()}")
        for product in self.__products:
            product.details(space + 2)

if __name__ == "__main__":
    product1 = Product("Stout Café de Olla", 7)
    product2 = Product("Colimita", 5)
    product3 = Product("London Porter", 10)
    product4 = Product("Erdinger", 6)

    mex_package = Package("Mexican Beers")
    mex_package.add(product1)
    mex_package.add(product2)

    foreign_package = Package("Foreign Beers")
    foreign_package.add(product3)
    foreign_package.add(product4)

    sale_package = Package("Total Sale")
    sale_package.add(mex_package)
    sale_package.add(foreign_package)

    sale_package.details()


