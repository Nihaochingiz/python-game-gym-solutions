def ascent(depth, rate):
    if depth == 0:
        return []
    result = []
    while depth > 0:
        depth -= rate
        if depth < 0:
            depth = 0
        result.append(depth)
    return result


ascent(11, 4)  # → [7, 3, 0]
ascent(4, 4)  # → [0]