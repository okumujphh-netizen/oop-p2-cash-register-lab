#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # Validate discount percentage
    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # Add an item to the cash register
    def add_item(self, item, price, quantity=1):
        self.total += price * quantity

        # Record each purchased unit
        self.items.extend([item] * quantity)

        # Store transaction details
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }

        self.previous_transactions.append(transaction)

    # Apply the discount
    def apply_discount(self):
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return

        # Calculate the original subtotal
        subtotal = sum(
            transaction["price"] * transaction["quantity"]
            for transaction in self.previous_transactions
        )

        # Apply discount
        self.total = subtotal * (1 - self.discount / 100)

        # Display total without unnecessary decimal zeros
        print(f"After the discount, the total comes to ${self.total:g}.")

    # Void the most recent transaction
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()

        self.total -= transaction["price"] * transaction["quantity"]

        # Remove the purchased items
        for _ in range(transaction["quantity"]):
            self.items.remove(transaction["item"])