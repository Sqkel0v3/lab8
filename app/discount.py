DISCOUNT_THRESHOLD = 5000  # сумма, начиная с которой действует скидка, руб.
DISCOUNT_PERCENT = 5  # размер скидки, %


def final_price(amount: int) -> int:
    """Сумма заказа со скидкой, округлённая вниз до целого рубля."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= DISCOUNT_THRESHOLD:
        return amount * (100 - DISCOUNT_PERCENT) // 100
    return amount
