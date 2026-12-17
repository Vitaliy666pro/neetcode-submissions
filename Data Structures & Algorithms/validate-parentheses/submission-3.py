class Solution:
    def isValid(self, s: str) -> bool:
        
        close_to_open = {")": "(", "]": "[", "}": "{"}

        stack = []

        for char in s:
            if char in close_to_open:
                if not stack or close_to_open[char] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return not stack





        