class Solution:
    def isValid(self, s: str) -> bool:
        closing_bracket = {
            '}': '{',
            ']': '[',
            ')': '('
        }

        res = []
        
        for c in s:
            # if c not in s:
            #     res.append(c)
            if res and c in closing_bracket:
                if closing_bracket[c] == res[-1]:
                    res.pop()
                else:
                    return False
            else:
                res.append(c)
        return True if not res else False
