# DIP: Definition: High-level modules should not depend on low-level modules. 
# Both should depend on abstractions.

# Example: Bad Design
class Email:
    def send_email(self, message):
        print(f"Sending email: {message}")


class Notification:
    def __init__(self):
        self.email = Email()

    def send(self, message):
        self.email.send_email(message)

"""
Here:
- Notification is the high-level module. It handles notification logic.
- Email is the low-level module. It handles email delivery.
The problem: Notification is tightly coupled to Email.

What happens if you want to support SMS or WhatsApp?

You have to modify the Notification class.

Solution — Apply DIP: Introduce an abstraction that both classes depend on.
"""

from abc import ABC, abstractmethod

# Abstraction
class MessageSender(ABC):
    @abstractmethod
    def send(self, message):
        pass

# Low-level modules
class Email(MessageSender):
    def send(self, message):
        print(f"Sending email: {message}")

class SMS(MessageSender):
    def send(self, message):
        print(f"Sending SMS: {message}")

# High-level module
class Notification:
    def __init__(self, sender:MessageSender):
        self.sender = sender

    def notify(self, message):
        self.sender.send(message)



if __name__ == "__main__":
    email = Email()
    notification = Notification(email)
    notification.notify("Your order has been shipped!")

    sms = SMS()
    notification = Notification(sms)
    notification.notify("Your order has been shipped!")
