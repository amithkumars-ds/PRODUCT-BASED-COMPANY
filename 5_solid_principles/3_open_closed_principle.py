# Open Close Principle: Open for extension, Closed for Modification

# Example: Bad Design
class Notification:

    def send(self, notification_type, message):

        if notification_type == "email":
            print(f"Sending email: {message}")

        elif notification_type == "sms":
            print(f"Sending SMS: {message}")

        elif notification_type == "slack":
            print(f"Sending Slack message: {message}")

# Every time you introduce a new notification provider, you modify this class.
# This creates a maintenance problem.
# The goal of OCP is to introduce new functionality without repeatedly modifying existing, stable code.

# Example: Good Design
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        print(f"Email sent: {message}")


class SMSNotification(Notification):
    def send(self, message):
        print(f"SMS sent: {message}")

class SlackNotification(Notification):
    def send(self, message):
        print(f"Slack sent: {message}")

def notify(notification: Notification, message: str):
    notification.send(message)


if __name__ == "__main__":
    providers = [
        EmailNotification(),
        SMSNotification(),
        SlackNotification()
    ]

    for provider in providers:
        notify(provider, "Hello!")
