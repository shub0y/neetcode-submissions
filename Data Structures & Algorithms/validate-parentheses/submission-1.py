class Solution:
    def isValid(self, s: str) -> bool:
        open_to_close = {"(": ")", "{" : "}", "[": "]"}
        stack =[]

        for c in s:
            if c in open_to_close:
                stack.append(open_to_close[c])
            elif not stack or stack.pop() != c:
                return False
        
        return not stack