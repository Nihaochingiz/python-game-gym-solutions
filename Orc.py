class Orc:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        return self.hp
    def is_alive(self):
        return self.hp > 0


grom_orc = Orc('Grom', 50)  # → 38
print(grom_orc.take_damage(12))
print(grom_orc.is_alive())
