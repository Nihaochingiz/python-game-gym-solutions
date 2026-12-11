def round_balance(balance: int, reward : int) -> int:
    return balance + reward

print(round_balance(1200, 300))  # → 1500
print(round_balance(0, 0))  # → 0