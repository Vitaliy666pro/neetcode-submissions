class Solution:
    def isValid(self, s: str) -> bool:
        
        closing_bracket_dict = {")":"(", "}":"{", "]":"["}

        stack = []

        for bracket in s:
            if bracket in closing_bracket_dict and stack !=[]:
                if closing_bracket_dict[bracket] != stack.pop():
                    return False
            else:
                stack.append(bracket)
        
        return not stack
                

        