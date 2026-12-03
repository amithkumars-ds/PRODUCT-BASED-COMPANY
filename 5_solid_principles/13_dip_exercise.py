"""
DIP: High-level modules should not depend on low-level modules. Both should depend on abstractions.

Scenario: Notification System

You're building a notification service for an e-commerce application.
Initially, the application sends notifications only through email.

Requirements:
1. NotificationService sends a notification.
2. EmailSender handles email delivery.
3. The notification service uses EmailSender to send messages.

Your task: Implement these two classes:
- NotificationService
- EmailSender
"""

class NotificationService:
    def send(self, notification):
        print("Notification sent!")

class EmailSender(NotificationService):
    def send(self, email):
        print("Email sent!")

"""
Let's introduce the first requirement change

The business now wants:
- Email notifications
- SMS notifications
- WhatsApp notifications

Using your current design, how would you implement these?
"""

from abc import ABC, abstractmethod
class NotificationSender:
    @abstractmethod
    def send(self, message):
        pass

class EmailSender(NotificationService):
    def send(self, email):
        print("Email sent!")

class SMSSender(NotificationService):
    def send(self, sms):
        print("SMS sent!")

class WhatsappSender(NotificationService):
    def send(self, whatsapp_message):
        print("Whatsapp message sent!")



"""
The actual NotificationService should receive a sender from outside, ideally through its constructor.

Your challenge
Implement:
1. NotificationSender(ABC) with abstract send().
2. Three concrete senders.
3. NotificationService that accepts a sender through __init__.
4. A method that sends a notification using the injected sender.

Important test: Can you switch from email to SMS by changing only the object passed into NotificationService, without modifying NotificationService itself?
"""

from abc import ABC, abstractmethod

class NotificationTemplate(ABC):
    @abstractmethod
    def send(self, notification):
        pass

class EmailNotificationService(NotificationTemplate):
    def send(self, notification):
        print("Email sent!")

class SMSNotificationService(NotificationTemplate):
    def send(self, notification):
        print("SMS sent!")

class WhatsappNotificationService(NotificationTemplate):
    def send(self, notification):
        print("Whatsapp msg sent!")

class NotificationService:
    def __init__(self, sender:NotificationTemplate):
        self.sender = sender

    def send_notification(self, notification):
        self.sender.send(notification)


if __name__ == "__main__":
    sender = EmailNotificationService()
    service = NotificationService(sender)
    service.send_notification("Hola Amigo!")
