class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] 
        for char in s:
            if len(stack) == 0:
                stack.append(char)
            elif self.closing(stack[-1], char):
                stack.pop()
            else:
                stack.append(char)

        return len(stack) == 0
       
    
    def closing(self, start: str, end: str) -> bool:
        if start == '(' and end == ')':
            return True
        elif start == '[' and end == ']':
            return True
        elif start == '{' and end == '}':
            return True
        else:
            return False