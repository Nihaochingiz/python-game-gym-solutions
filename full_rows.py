def is_all_hashes(s):
    return isinstance(s, str) and len(s) > 0 and set(s) == {"#"}

def full_rows(board):
    counter = 0
    for element in board:
        if is_all_hashes(element):
            counter += 1
    return counter


print(full_rows(['###', '#.#', '###']))  # → 2
print(full_rows(['', ' ', '#']))  # → 1