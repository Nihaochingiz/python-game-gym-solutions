class RoundNumbers:
    def __init__(self, total):
        self.total = total
        self.current = 0
    def __iter__(self):
        return self
    def __next__(self):
        self.current += 1
        if self.current > self.total:
            raise StopIteration
        return self.current

print(list(RoundNumbers(3)))  # → [1, 2, 3]
# print(next(RoundNumbers(0)))  # вызывает StopIteration