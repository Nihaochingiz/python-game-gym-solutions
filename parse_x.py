def parse_x(text):
    n = int(text)  # может кинуть ValueError
    if -30000 <= n <= 3000:
        return n
    else:
        raise ValueError(f"Value {n} out of range [-30000, 3000]")