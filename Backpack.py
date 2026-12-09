class Backpack:
    def __init__(self, capacity):                # конструктор
        self.capacity = capacity                 # лимит слотов
        self._items = []                         # пустой список предметов

    def add(self, item):                         # добавить предмет
        if len(self._items) >= self.capacity:    # мест нет?
            return False                         # → неудача
        self._items.append(item)                 # кладём предмет
        return True                              # → успех (не item!)

    def items(self):                             # список предметов
        return self._items[:]                    # копия, чтобы не портить извне


test = Backpack(0).add('stone')
test = Backpack(0).add('stone')
test = Backpack(0).add('stone')
print(Backpack(0).add('stone'))# → False
# (lambda bag: (bag.add('wood'), bag.add('wood'), bag.add('sand'), bag.items()))(Backpack(2))  # → (True, True, False, ['wood', 'wood'])