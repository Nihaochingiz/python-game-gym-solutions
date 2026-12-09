class Party:
    def __init__(self, members):
        self._members = tuple(members)
    def __len__(self):
        return len(self._members)
    def __iter__(self):
        return iter(self._members)

print((len(Party(['A', 'B']))))
print((lambda p: (list(p), list(p)))(Party(iter(['A', 'A']))))  # → (['A', 'A'], ['A', 'A'])