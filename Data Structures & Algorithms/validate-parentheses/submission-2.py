class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closePairs = { ')' : '(', ']': '[', '}': '{'}

        for c in s:
            if c in closePairs:
                if stack and closePairs[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return stack == []