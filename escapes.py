def escapes(remaining, travel, door_open):
    if door_open and travel <= remaining:
        return True
    return False