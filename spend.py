def spend(balance, price):
    if balance < 0 or price < 0 or price > balance:
        raise ValueError(f"Отрицательный баланс, цена или нехватка монет")
    return price - balance


print(spend(10, 10))  # → 0
print(spend(10, 11)) # вызывает ValueError