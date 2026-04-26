from abc import ABC, abstractmethod

class Subject(ABC):
    @abstractmethod
    def action(self):
        pass

class RealSubject(Subject):
    def action(self):
        print("RealSubject: Performing the action.")

class Proxy(Subject):
    def __init__(self, real_subject: RealSubject):
        self.__real_subject = real_subject
        self.__authorized = False

    def action(self):
        if self.__authorized:
            print("Proxy: Access allowed.")
            self.__real_subject.action()
        else:
            print("Proxy: Access denied.")

    def login(self, user: str, password: str):
        if user == "admin" and password == "password":
            self.__authorized = True

def some(subject: Subject):
    subject.action()

real_subject = RealSubject()
some(real_subject)
print()

proxy = Proxy(real_subject)
some(proxy)
proxy.login("asdasd", "password")
some(proxy)
proxy.login("admin", "password")
some(proxy)


