def common_hours(schedules):
    if not schedules:
        return []
    sets = [set(s) for s in schedules]
    common = sets[0].intersection(*sets[1:])
    return sorted(common)


print(common_hours([[7, 8, 9], [9, 8], [8, 10]]))  # → [8]
print(common_hours([[3, 1, 3]]))  # → [1, 3]