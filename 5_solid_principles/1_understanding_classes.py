class Payment:

    def __init__(self, customer_name, amount):
        self.name = customer_name
        self.status = "Pending"
        self.amount = amount  # Uses property setter

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        if self.status == "Completed":
            raise ValueError("Cannot modify a completed payment")

        if value <= 0:
            raise ValueError("Amount must be greater than zero")

        self._amount = value

    def process_payment(self):
        if self.status == "Completed":
            raise ValueError("Payment has already been processed")

        self.status = "Completed"
        return f"Status: {self.status}"

    def display_details(self):
        return (
            f"Customer: {self.name}, "
            f"Amount: {self.amount}, "
            f"Status: {self.status}"
        )


if __name__ == "__main__":

    payment1 = Payment("Kumar", 1500)

    print(payment1.process_payment())
    print(payment1.display_details())
