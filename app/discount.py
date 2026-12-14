import os

DISCOUNT_THRESHOLD = 5000
DISCOUNT_PERCENT = 5


def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= DISCOUNT_THRESHOLD:
        return amount * (100 - DISCOUNT_PERCENT) // 100
    return amount
