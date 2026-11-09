from abc import ABC, abstractmethod
from typing import Dict, List, Any


class StockChecker(ABC):
    @abstractmethod
    def check(self, concepts: List[Dict[str, Any]]) -> bool:
        pass


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, customer_id: int, concepts: List[Dict[str, Any]]) -> None:
        pass


class NotificationService(ABC):
    @abstractmethod
    def send(self, customer_id: int) -> None:
        pass


class Stock(StockChecker):
    def check(self, concepts: List[Dict[str, Any]]) -> bool:
        # Business logic for inventory check
        return True


class Payment(PaymentProcessor):
    def pay(self, customer_id: int, concepts: List[Dict[str, Any]]) -> None:
        print(f"Payment processed successfully for customer ID: {customer_id}")


class Email(NotificationService):
    def send(self, customer_id: int) -> None:
        print(f"Confirmation email sent to customer ID: {customer_id}")


class OrderFacade:
    def __init__(
        self,
        stock_checker: StockChecker,
        payment_processor: PaymentProcessor,
        notification_service: NotificationService
    ) -> None:
        self._stock_checker = stock_checker
        self._payment_processor = payment_processor
        self._notification_service = notification_service

    def create_payment(self, concepts: List[Dict[str, Any]], customer_id: int) -> None:
        if self._stock_checker.check(concepts):
            self._payment_processor.pay(customer_id, concepts)
            self._notification_service.send(customer_id)
        else:
            print("Stock check failed. Order could not be completed.")


if __name__ == "__main__":
    concepts = [
        {"id": 1, "quantity": 10},
        {"id": 2, "quantity": 20},
        {"id": 3, "quantity": 15}
    ]

    # Dependency Injection pattern applied to the Facade
    stock = Stock()
    payment = Payment()
    email = Email()

    facade = OrderFacade(
        stock_checker=stock,
        payment_processor=payment,
        notification_service=email
    )
    
    facade.create_payment(concepts, customer_id=1)