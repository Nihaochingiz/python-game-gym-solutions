def block_needed(cards, incoming):
    if incoming == 0:
        return 0
    total = 0
    for i, value in enumerate(cards, start = 1):
        total += value
        if total >= incoming:
            return i
    return None



print(block_needed([3, 5, 6], 8))  # → 2)
print(block_needed([3], 0))  # → 0)