def deepest(steps):
    best = 0
    current = 0
    for step in steps:
        current += step
        if current > best:
            best = current
    return best

print(deepest([4, -2, 6, -7]))  # → 8
# deepest([-4, 1])  # → 0