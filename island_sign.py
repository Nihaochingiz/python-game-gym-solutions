def island_sign(name, width):
    return name.strip()[:width].ljust(width, '.')


island_sign('  Луна ', 6)  # → 'Луна..'
island_sign('Island', 3)  # → 'Isl'