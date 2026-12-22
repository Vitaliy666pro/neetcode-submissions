class Solution:
    def isValid(self, s: str) -> bool:
        
        brackets = {"}":"{", 
                    ")":"(",
                    "]":"["}

        stack = []

        for sym in s:
            if sym in brackets and stack !=[]:
                if brackets[sym] != stack.pop():
                    return False
            else:
                stack.append(sym)

        return not stack