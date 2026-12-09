from collections import deque

class FactoryQueue:
    def __init__(self):
        self._items = deque()
    def enqueue(self, recipe):
        self._items.append(recipe)

    def next_recipe(self):
        if not self._items:
            return None
        return self._items.popleft()

print(FactoryQueue().next_recipe())  # → None
print((lambda q: (q.enqueue('gear'), q.enqueue('wire'), [q.next_recipe() for _ in range(3)])[-1])(FactoryQueue()))  # → ['gear', 'wire', None]