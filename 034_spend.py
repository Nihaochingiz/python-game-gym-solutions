def spend(balance, price):
    if balance < 0 or price < 0 or price > balance:
        raise ValueError(f"Отрицательный баланс, цена или нехватка монет")
    return price - balance
