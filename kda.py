def kda(kills, deaths, assists):
    if kills < 0  or deaths < 0 or assists < 0:
        raise ValueError(f'Одно из чисел отрицательное')
    else:
        score = (kills + assists) / (deaths if deaths != 0 else 1)
        return score



print(kda(6, 4, 3))  # → 2.25
print(kda(1, 0, 3))  # → 4.0