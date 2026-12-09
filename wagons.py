def wagons(plates, capacity):
    # (a + b - 1) // b
    min_wagons_trasport = (plates + capacity - 1) // capacity
    return min_wagons_trasport
