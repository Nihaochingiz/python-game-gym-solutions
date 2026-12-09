def parse_score(text):
    parts = text.split(':')
    if len(parts) != 2:
        raise ValueError('Счёт должен состоять из двух частей')

    try:
        left, right = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError('Обе части счёта должны быть целыми числами') from None

    if left < 0 or right < 0:
        raise ValueError('Счёт не может быть отрицательным')

    return left, right

print(parse_score('13: 5'))  # → (13, 5)
print(parse_score('7:2:1'))  # вызывает ValueError