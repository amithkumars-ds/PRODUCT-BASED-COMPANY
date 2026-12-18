class PaymentService:
    def charge(self, amount):
        pass

class RazorpayGateway:
    def make_payment(self, amount_in_paise):
        print(f"Payment of {amount_in_paise} paise processed")

class PaymentAdapter:
    def __init__(self, payment_processor):
        self.payment_processor = payment_processor

    def charge(self, amount):
        amount_in_paise = amount * 100
        self.payment_processor.make_payment(amount_in_paise)


if __name__ == "__main__":
    payment = RazorpayGateway()
    adapter = PaymentAdapter(payment)
    adapter.charge(500)
