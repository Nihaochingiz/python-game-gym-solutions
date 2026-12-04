def merge_loot(bags):
    result = {}
    for item in bags:
        for key, value in item.items():
            result[key] = result.get(key, 0) + value
    return result


print(merge_loot([{'ore': 2}, {'ore': 4, 'gem': 1}]))  # → {'ore': 6, 'gem': 1}
print(merge_loot([])) # → {}