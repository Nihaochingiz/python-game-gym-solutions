def heal(hp, maximum, amount):
    if hp == 0:
        return 0
    hp_after_heal = hp + amount
    if hp_after_heal >= maximum:
        return maximum
    return hp_after_heal
