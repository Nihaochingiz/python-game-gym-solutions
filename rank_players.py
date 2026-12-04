def rank_players(scores):
    return [
        name for name, _ in
        sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    ]



print(rank_players({'Cy': 10, 'A': 10, 'B': 11}))  # → ['B', 'A', 'Cy']
print(rank_players({'A': 0, 'B': 2}))  # → ['B', 'A']