def rarity_index(drops):
    result = {}
    for item,rarity in drops:
        result.setdefault(rarity, set()).add(item)
    return result

print(rarity_index([('sword', 'rare'), ('ring', 'rare'), ('ring', 'mythic')]))
# → {'rare': {'sword', 'ring'}, 'mythic': {'ring'}}
rarity_index([('a', 'r'), ('a', 'r')])  # → {'r': {'a'}}
