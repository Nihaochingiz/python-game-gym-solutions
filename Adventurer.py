class Adventurer:
    def __init__(self, name):
        self.name = name
    def role(self):
        return 'adventurer'

class Cleric(Adventurer):
    def role(self):
        return 'healer'

print(Cleric('Mira').role())  # → 'healer'
print((Cleric('Mira').name, isinstance(Cleric('Mira'), Adventurer)))  # → ('Mira', True)