class Solution:
    def isValid(self, s: str) -> bool:
        bracket = {'(':')', '[':']', '{':'}'}
        stack = []
        
        for c in s:
            # if open, append
            if c in bracket:
                stack.append(c)
            # if close, check if the last item == the open one. If yes -> pop the last one out
            if c in bracket.values():
                if len(stack) > 0 and bracket.get(stack[-1]) == c:
                    stack.pop()
                else:
                    stack.append(c)

        print(stack)

        if stack:
            return False
        else:
            return True


