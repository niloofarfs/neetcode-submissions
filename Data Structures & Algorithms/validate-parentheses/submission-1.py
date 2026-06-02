class Solution:
    def isValid(self, s: str) -> bool:
        closings = []

        closings.append(s[-1])
        s = s[:-1]
                
        while len(s):
            if len(closings) and self.match(s[-1], closings[-1]):
                closings.pop()
                s = s[:-1]
            else:
                closings.append(s[-1])
                s = s[:-1]
                        
        
        
        return len(closings) == 0
        
    def match(self, c1: chr, c2: chr) -> bool:
        matches = {'(': ')', '{': '}', '[': ']', }
        return c1 in matches and matches[c1] == c2