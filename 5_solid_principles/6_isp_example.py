# Refactor the code below to fit ISP principle
class PaymentProcessor:
    def pay(self):
        pass

    def refund(self):
        pass

    def generate_invoice(self):
        pass

    def process_crypto(self):
        pass

# Refactored code
class Payable:
    def pay(self):
        pass

class Refundable:
    def refund(self):
        pass

class InvoiceGenertable:
    def generate_invoice(self):
        pass

class Crypto(Payable):
    def pay(self):
        pass

class CreditCardProcessor(Payable, Refundable, InvoiceGeneratable):
    def pay(self):
        pass

    def refund(self):
        pass

    def generate_invoice(self):
        pass

class RefundOnlyProcessor(Refundable):
    def refund(self):
        pass

