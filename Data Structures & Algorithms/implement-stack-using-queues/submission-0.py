class MyStack:

    def __init__(self):
        self.aQ = deque()
        self.bQ = deque()

    def push(self, x: int) -> None:
        if len(self.aQ) > 0:
            self.aQ.append(x)
        else:
            self.bQ.append(x)

    def pop(self) -> int:
        if self.empty():
            return False
        if len(self.aQ) == 0:
            emptyQ = self.aQ
            filledQ = self.bQ
        else:
            emptyQ = self.bQ
            filledQ = self.aQ
        
        while len(filledQ) > 1:
            emptyQ.append(filledQ.popleft())

        return filledQ.popleft()
            
        
            
            

    def top(self) -> int:
        if self.empty():
            return False
        if len(self.aQ) == 0:
            emptyQ = self.aQ
            filledQ = self.bQ
        else:
            emptyQ = self.bQ
            filledQ = self.aQ
        
        while len(filledQ) > 0:
            last = filledQ.popleft()
            emptyQ.append(last)
            
        return last

    def empty(self) -> bool:
        return len(self.aQ) == 0 and len(self.bQ) == 0 
        
        

# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()