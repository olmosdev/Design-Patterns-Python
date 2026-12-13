from __future__ import annotations
from abc import ABC, abstractmethod


class Handler(ABC):
    def __init__(self, next_handler: Handler | None = None) -> None:
        self._next: Handler | None = next_handler

    @abstractmethod
    def handle(self, request: str) -> None:
        pass


class ConcreteHandlerA(Handler):
    def handle(self, request: str) -> None:
        if request == "A":
            print("Executing A")
        elif self._next:
            print("Passing to the next handler")
            self._next.handle(request)


class ConcreteHandlerB(Handler):
    def handle(self, request: str) -> None:
        if request == "B":
            print("Executing B")
        elif self._next:
            print("Passing to the next handler")
            self._next.handle(request)


class ConcreteHandlerDefault(Handler):
    def handle(self, request: str) -> None:
        print("Executing Default")


concrete_handler_default = ConcreteHandlerDefault()
concrete_handler_b = ConcreteHandlerB(concrete_handler_default)
chain = ConcreteHandlerA(concrete_handler_b)

print("Case 1 - Handling 'A'")
chain.handle("A")
print("Case 2 - Handling 'B'")
chain.handle("B")
print("Case 3 - Handling 'asd'")
chain.handle("asd")



