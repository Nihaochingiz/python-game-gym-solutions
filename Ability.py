class Ability:
    def __init__(self, cooldown):
        self.cooldown = cooldown
        self.last = None
    def use(self, now):
        if self.last is None:
            self.last = now
            return True
        if now - self.last >= self.cooldown:
                self.last = now
                return True
        return False


print((lambda a: [a.use(t) for t in (0, 3, 5, 6, 10)])(Ability(5)))  # → [True, False, True, False, True]
(lambda a: [a.use(2), a.use(2)])(Ability(0))  # → [True, True]