def normalize_role(text):
    role = text.strip().lower()
    roles = ["top", "jungle", "mid", "adc", "support"]
    if role not in roles:
        raise ValueError('Данная роль не подходит')
    else:
        return role

print(normalize_role('  MiD '))  # → 'mid'
print(normalize_role('coach'))  # вызывает ValueError