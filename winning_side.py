from typing import Literal

def winning_side(ct: int, t: int) -> Literal['CT', 'T', 'draw']:
    if ct > t:
        return 'CT'
    elif t > ct:
        return 'T'
    else:
        return 'draw'

print(winning_side(2, 1))  # → 'CT'
print(winning_side(0, 0))  # → 'draw'