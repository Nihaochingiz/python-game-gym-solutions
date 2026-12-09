class Dive:
    def __init__(self, limit):
        self.limit = limit
        self._depth = 0
    def descend(self, meters):
        self._depth = min(self._depth + meters, self.limit)
        return self._depth
    @property
    def depth(self):
        return self._depth

print(Dive(22).depth)  # → 0
print((lambda d: (d.descend(8), d.descend(9), d.depth))(Dive(10)))  # → (8, 10, 10)