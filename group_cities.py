def group_cities(records):
    cities = {}
    for record in records:
        cities.setdefault(record[0], []).append(record[1])
    return cities


print(group_cities([('A', 'X'), ('B', 'Z'), ('A', 'Y')]))  # → {'A': ['X', 'Y'], 'B': ['Z']}
print(group_cities([('A', 'X'), ('A', 'X')]))  # → {'A': ['X', 'X']}