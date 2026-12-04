def unique_ingredients(names):
    unique = list(dict.fromkeys(names))
    return unique

print(unique_ingredients(['salt', 'moss', 'salt', 'ice']))  # → ['salt', 'moss', 'ice']
print(unique_ingredients(['A', 'a', 'A']))  # → ['A', 'a']