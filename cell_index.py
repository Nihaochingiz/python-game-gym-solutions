def cell_index(cell, size):
    if size <= 0:
        raise ValueError("size must be positive")
    if not isinstance(cell, str):
        raise ValueError("cell must be a string")
    parts = cell.split(',')
    if len(parts) != 2:
        raise ValueError("cell must contain exactly two integers separated by a comma")
    try:
        row = int(parts[0].strip())
        col = int(parts[1].strip())
    except ValueError:
        raise ValueError("cell must contain two integers")
    if not (0 <= row < size and 0 <= col < size):
        raise ValueError("coordinates out of range")
    return row * size + col


cell_index('2, 1', 4)  # → 9
cell_index('0,4', 4)  # вызывает ValueError