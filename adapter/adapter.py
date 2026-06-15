from abc import ABC, abstractmethod

class Target(ABC):
    @abstractmethod
    def payment(self, amount: float):
        pass
# Object that does not fit the original design
class Adaptee:
    def __init__(self):
        self.__connected = False

    def connect(self):
        print(f"Connecting to API")
        self.__connected = True

    def pay(self, amount: float):
        if self.__connected:
            print(f"Making the payment of ${amount} MXN")

class Adapter(Target):
    def __init__(self, adaptee: Adaptee):
        self.__adaptee = adaptee

    def payment(self, amount: float):
        self.__adaptee.connect()
        self.__adaptee.pay(amount)

def create_order(pay: Target, amount: float):
    pay.payment(amount)
    print(f"Invoice created")
    print(f"Sending Invoice by Email")

adaptee = Adaptee()
adapter = Adapter(adaptee)

create_order(adapter, 15)


