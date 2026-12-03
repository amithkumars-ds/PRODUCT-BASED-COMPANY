"""
OCP Principle: Open for extension, closed for modification.

Scenario: Payment Discount Engine

You're building an e-commerce application.

Different customers receive different discounts:
- Regular customers: 5%
- Premium customers: 10%
- VIP customers: 20%
"""

class DiscountCalculator:
    def discount_calc(self, customer_type:str):
        if customer_type == "regular":
            discount_percent = 5
        elif customer_type == "premium":
            discount_percent = 10
        elif customer_type == "vip":
            discount_percent = 20
        else:
            raise ValueError("Invalid Customer Type!")

"""
Now, business requirements evolve.

Your company introduces:
1. Employee discount — 15%
2. Festival discount — 25%
3. Student discount — 12%
4. Senior citizen discount — 18%

And next month, marketing might introduce more.
"""

class DiscountCalculator:
    def employee_discount(self):
        return 15

    def festival_discount(self):
        return 25

    def student_discount(self):
        return 12

    def senior_citizen_discount(self):
        return 18


"""
Marketing now wants to offer discounts through independently developed promotional modules.

For example:
- DiwaliDiscount
- BlackFridayDiscount
- EmployeeDiscount

The checkout system should calculate discounts without knowing which 
specific discount implementation it is using.

Your challenge:
How would you redesign this so that adding a new discount doesn't require 
modifying the existing DiscountCalculator?
"""

from abc import ABC, abstractmethod
from decimal import Decimal

class DiscountTemplate(ABC):
    @abstractmethod
    def discount(self):
        pass

class DiwaliDiscount(DiscountTemplate):
    def discount(self):
        return 15

class BlackFridayDiscount(DiscountTemplate):
    def discount(self):
        return 10

class EmployeeDiscoun(DiscountTemplate):t
    def discount(self):
        return 5

class DiscountCalculator:
    def validate_price(self, price):
        self.price = Decimal(str(price).strip())

        if not self.price.is_finite() or self.price <= 0:
            raise ValueError(f"Invalid price: {self.price}")
        elif self.price.as_tuple().exponent < -2:
            raise ValueError(f"Invalid price: {self.price}")

        return self.price

    def compute_discounted_price(self, original_price, discount_maker:DiscountTemplate):
        validated_price = self.validate_price(original_price)
        
        discount_amount = discount_maker.discount() * validated_price
        final_amount = validated_price - discount_amount

        return final_amount


"""
Imagine tomorrow the company introduces: BlackFridayMegaDiscount with 40% discount,

we can simply do,

class BlackFridayMegaDiscount(DiscountTemplate):
    def discount(self):
        return Decimal("40")

without touching DiscountCalculator ever!!
"""

