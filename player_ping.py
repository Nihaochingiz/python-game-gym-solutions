def player_ping(pings: dict[str, int], player: str)-> int | None:
    return pings.get(player)

print(player_ping({'Ada': 21, 'Lin': 0}, 'Lin'))  # → 0
print(player_ping({'Ada': 21}, 'Lin'))  # → None