def craftable(recipes, stock):
    result = []
    for name, materials in recipes.items():
        if all(need <= stock.get(material, 0) for material, need in materials.items()):
            result.append(name)
    return sorted(result)


print(craftable({'kit': {'cloth': 2}, 'bag': {'cloth': 2}, 'lamp': {'wire': 1}}, {'cloth': 2}))
# → ['bag', 'kit']
print(craftable({'gift': {}}, {}))  # → ['gift']