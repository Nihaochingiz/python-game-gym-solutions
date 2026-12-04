def jumps(fuel, cost):
    fuel_left = []
    while fuel >= cost:
        fuel -= cost
        fuel_left.append(fuel)
    return fuel_left



print(jumps(10, 4))  # → [6, 2]
print(jumps(8, 4))  # → [4, 0]