def find_discount_rate(original_price: float,discounted_price: float) -> int:
    return round((original_price - discounted_price) / original_price * 100)

print(f'{find_discount_rate(305.73,198.72)}%')