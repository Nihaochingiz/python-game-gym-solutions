def shared_heroes(left, right):
    left_set = set(left)
    right_set = set(right)
    return sorted(left_set & right_set)


print(shared_heroes(['Mercy', 'Ana', 'Ana'], ['Mercy', 'Ana', 'Dva']))  # → ['Ana', 'Mercy']
print(shared_heroes([], ['Ana']))  # → []