def species_counts(catches):
    counts = {}
    for specie in catches:
        counts[specie] = counts.get(specie, 0) + 1
    return counts


print(species_counts(['Eevee', 'Abra', 'Eevee']))  # → {'Eevee': 2, 'Abra': 1}
print(species_counts([]))  # → {}