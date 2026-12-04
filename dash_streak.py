def dash_streak(events):
    best = 0
    current = 0
    for event in events.strip():
        if event == "D":
            current += 1
            if current > best:
                best = current
        else:
            current = 0
    return best


print (dash_streak('DDXDDDXD'))  # → 3
print (dash_streak('DDD'))  # → 3