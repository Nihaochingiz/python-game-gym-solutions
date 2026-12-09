class Score:
    def __init__(self):
        self.home = 0
        self.away = 0
    def goal(self, team):
        if team == 'home':
            self.home += 1
        elif team == 'away' :
            self.away += 1
        else:
            raise ValueError(f'Некорректная команда, нужны или home или away')

class Scoreboard:
    def __init__(self, score):
        self.score = score
    def render(self):
        return f"{self.score.home}:{self.score.away}"

print(Scoreboard(Score()).render()) # → '0:0'
print((lambda s: (lambda b: (s.goal('away'), s.goal('home'), s.goal('home'), b.render())[-1])(Scoreboard(s)))(Score()))  # → '2:1'