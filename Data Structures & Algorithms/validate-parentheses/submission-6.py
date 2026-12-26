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
            if c in closing_bracket:
                if res and closing_bracket[c] == res[-1]:
                    res.pop()
                else:
                    return False
            else:
                res.append(c)
        return not res
