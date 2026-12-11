from typing import TypedDict

class RoundCard(TypedDict):
    player: str
    kills: int
    survived: bool

def round_card(player: str, kills: int, survived: bool) -> RoundCard:
    return {
            'player': player,
            'kills':kills,
            'survived':survived,
            }

print(round_card('Ada', 3, True))  # → {'player': 'Ada', 'kills': 3, 'survived': True}
print(round_card('Lin', 0, False))  # → {'player': 'Lin', 'kills': 0, 'survived': False}