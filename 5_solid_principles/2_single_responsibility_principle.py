# Definition: A class should have only one reason to change

# Example: Bad Design
class Payment:

    def process_payment(self, amount):
        print(f"Processing payment: {amount}")

    def generate_invoice(self, amount):
        print(f"Generating invoice: {amount}")

    def send_email(self, email):
        print(f"Sending email to: {email}")

    def save_to_database(self, amount):
        print(f"Saving payment: {amount}")

"""What's wrong here?

The Payment class has four different responsibilities:
1. Payment processing.
2. Invoice generation.
3. Email notifications.
4. Database persistence.

Consider these changes:
- Finance team changes invoice formatting.
- Infrastructure team changes database technology.
- Notification team changes email provider.
- Payment team changes payment gateway.

All four changes potentially require modifying the same class.
This creates tight coupling and makes maintenance difficult."""

# Example: Good Design
class PaymentProcessor:
    def process_payment(self, amount):
        print(f"Processing payment: {amount}")


class InvoiceGenerator:
    def generate_invoice(self, amount):
        print(f"Generating invoice: {amount}")


class EmailService:
    def send_email(self, email):
        print(f"Sending email to: {email}")


class PaymentRepository:
    def save_payment(self, amount):
        print(f"Saving payment: {amount}")


"""SRP improves maintainability, testability and modularity by ensuring each class 
has one well-defined responsibility. Changes to one responsibility are less likely 
to affect unrelated functionality.

Question: Does one class having multiple methods violate SRP?

No. Multiple methods can support the same responsibility. 
SRP is about reasons to change, not method count.""""



