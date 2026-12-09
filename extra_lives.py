def extra_lives(coins, threshold=100):
    if not isinstance(coins, int) or isinstance(coins, bool):
        raise ValueError("coins must be an integer")
    if not isinstance(threshold, int) or isinstance(threshold, bool):
        raise ValueError("threshold must be an integer")
    if coins < 0:
        raise ValueError("coins must be non-negative")
    if threshold <= 0:
        raise ValueError("threshold must be positive")

    return coins // threshold


print(extra_lives(99))   # → 0
print(extra_lives(100))  # → 1