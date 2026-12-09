class Crop:
    def __init__(self, growth_days):
        self.age = 0
        self.growth_days = growth_days
    def water(self):
        self.age += 1
        return self.age
    def ready(self):
        return self.age >= self.growth_days

print(Crop(1).ready())  # → False
print((lambda c: (c.water(), c.ready(), c.water(), c.ready()))(Crop(2)))  # → (1, False, 2, True)