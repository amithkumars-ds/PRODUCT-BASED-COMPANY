from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def pay(self):
        pass


class Razorpay(PaymentGateway):
    def pay(self):
        print(f"Razorpay payment successful!") 

class Stripe(PaymentGateway):
    def pay(self):
        print(f"Stripe payment successful!") 


class OrderService():
    def __init__(self, payment_gateway:PaymentGateway):
        self.payment_gateway = payment_gateway

    def send_payment(self):
        self.payment_gateway.pay()



if __name__ == "__main__":
    # Dependency injection
    gateway = Stripe()
    order = OrderService(gateway)
    order.send_payment()
