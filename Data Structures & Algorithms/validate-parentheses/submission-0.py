class Solution:
    def isValid(self, s: str) -> bool:
        stack = {")": "(", "}": "{", "]": "["}
        open_brackets = list()
        
        for c in s:
            if c in stack:
                if open_brackets and open_brackets[-1] == stack[c]:
                    open_brackets.pop()
                else:
                    return False
            else:
                open_brackets.append(c)
        
        # if not open_brackets:
        #     return True
        # else:
        #     return False
        return True if not open_brackets else False

                
