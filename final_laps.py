def final_laps(times, count):
    last_laps = []
    if count == 0:
        return []
    if count > len(times):
        return times
    for i in range(count):
        last_laps.append(times[i - count])
    return last_laps
print(final_laps([37, 35, 33], 2))  # → [35, 33])



