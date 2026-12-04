def upgraded(copies):
    result = {}
    for key,value in copies.items():
        if value // 3 != 0:
            result[key] = value // 3
    return result




print(upgraded({'a': 7, 'b': 2, 'c': 3}))  # → {'a': 2, 'c': 1}
print(upgraded({'a': 0}))  # → {}
