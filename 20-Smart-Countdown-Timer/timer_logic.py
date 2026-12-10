import time
import math

class Timer:
    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self.total = self.left = 0
        self.deadline = None
    def configure(self, h, m, s):
        if not (0 <= h <= 99 and 0 <= m < 60 and 0 <= s < 60):
            raise ValueError('Use hours 0–99, minutes and seconds 0–59')
        self.total = self.left = h*3600+m*60+s
        self.deadline = None
    def start(self):
        if self.deadline is None and self.left > 0:
            self.deadline = self.clock()+self.left
    def remaining(self):
        if self.deadline is not None:
            self.left = max(0, self.deadline-self.clock())
            if self.left == 0: self.deadline = None
        return math.ceil(self.left)
    def pause(self):
        self.remaining()
        self.deadline = None
    def reset(self):
        self.deadline = None
        self.left = self.total
    def display(self):
        n = self.remaining()
        return f'{n//3600:02}:{n//60%60:02}:{n%60:02}'
