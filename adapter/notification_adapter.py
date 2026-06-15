from abc import ABC, abstractmethod

# Target
class Notification(ABC):
    @abstractmethod
    def send(self, sender: str, message: str):
        pass

# Original design
class NotificationSMS(Notification):
    def send(self, sender: str, message: str):
        print(f"Message being sent to {sender}: {message}")

# Adaptee
class NotificationEmail():
    def send(self, email: str, subject: str, message: str):
        print(f"Message being sent to {email} with the subject of {subject}: {message}")

# Adapter
class NotificationEmailAdapter(Notification):
    def __init__(self, notification_email: NotificationEmail, subject: str):
        self.__notification_email = notification_email
        self.__subject = subject

    def send(self, sender: str, message: str):
        self.__notification_email.send(sender, self.__subject, message)

# Original design
def create_order(notification: Notification, sender: str, message: str):
    print(f"Order created")
    print(f"Invoice is issued")
    notification.send(sender, message)

notification_sms = NotificationSMS()
create_order(notification_sms, "+123456789", "A payment notice")

notification_email = NotificationEmail()
notification_email_adapter = NotificationEmailAdapter(notification_email, "Notice")
# The original design remains unchanged
create_order(notification_email_adapter, "juan@gmail.com", "You haven't paid me!")



