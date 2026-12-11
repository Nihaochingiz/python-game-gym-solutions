from typing import TypeAlias
from collections import defaultdict

GoldEvent: TypeAlias = tuple[str, int]  # (имя, золото)

def gold_totals(events: list[GoldEvent]) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for name, gold in events:
        totals[name] += gold
    return dict(totals)

print(gold_totals([('Axe', 100), ('Lina', 90), ('Axe', 20)]))
# → {'Axe': 120, 'Lina': 90}
print(gold_totals([]))
# → {}