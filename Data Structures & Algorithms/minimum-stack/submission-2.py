class MinStack:

    def __init__(self):
        self.min = None
        self.minHistory = []
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min = val if (self.min is None or val < self.min) else self.min
        self.minHistory.append(self.min)
        print('\n min', self.min, '\n stack', self.stack, '\n minHistory', self.minHistory, '\n----------------')

    def pop(self) -> None:
        self.stack.pop()
        self.minHistory.pop()
        self.min = self.minHistory[-1] if len(self.minHistory) else None

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.min