import random

class DiceSession:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        self.history = []
    def roll(self, sides=6, count=1):
        if type(sides) is not int or sides not in (4,6,8,12,20) or type(count) is not int or not 1 <= count <= 6:
            raise ValueError('Choose supported sides and 1–6 dice')
        values = tuple(self.rng.randint(1,sides) for _ in range(count))
        self.history.append((sides, values))
        return values
    def stats(self):
        totals = [sum(v) for _,v in self.history]
        return len(totals), sum(totals)/len(totals) if totals else 0, max(totals, default=0)
    def reset(self):
        self.history.clear()
