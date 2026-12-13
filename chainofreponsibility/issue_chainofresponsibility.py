from abc import ABC, abstractmethod


class Handler(ABC):
    def __init__(self, issues: list[str], next_handler: "Handler | None" = None) -> None:
        self._issues: list[str] = issues
        self._next: "Handler | None" = next_handler

    @abstractmethod
    def handle(self, issue: str) -> None:
        pass


class Level1Support(Handler):
    def handle(self, issue: str) -> None:
        if issue in self._issues:
            print(f"Level 1: Resolving '{issue}'.")
        elif self._next:
            print("Level 1: Escalating the issue to the next level.")
            self._next.handle(issue)


class Level2Support(Handler):
    def handle(self, issue: str) -> None:
        if issue in self._issues:
            print(f"Level 2: Resolving '{issue}'.")
        elif self._next:
            print("Level 2: Escalating the issue to the next level.")
            self._next.handle(issue)


class Level3Support(Handler):
    def handle(self, issue: str) -> None:
        if issue in self._issues:
            print(f"Level 3: Resolving '{issue}'.")
        elif self._next:
            print("Level 3: Escalating the issue to the next level.")
            self._next.handle(issue)


class SupportManager(Handler):
    def handle(self, issue: str) -> None:
        print(f"Support Manager: Resolving the issue '{issue}'.")


manager = SupportManager([])
level3 = Level3Support(["database_error"], manager)
level2 = Level2Support(["bug", "user_delete", "exception"], level3)
chain = Level1Support(["password_reset", "user_create"], level2)

print("Handling a bug")
chain.handle("bug")
print("---")
print("Handling a password_reset")
chain.handle("password_reset")
print("---")
print("Handling a bdatabase_errorug")
chain.handle("database_error")
print("---")
print("Handling a unknown_issue")
chain.handle("unknown_issue")