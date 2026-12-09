def valid_pings(values):
    new_list = []

    for value in values:
        try:
            int_value = int(value)
        except ValueError:
            continue
        if int_value >= 0:
            new_list.append(int_value)
    return new_list

print(valid_pings([' 12', 'x', '-2', '0']))  # → [12, 0]
print(valid_pings(['3.5', 'none']))  # → []