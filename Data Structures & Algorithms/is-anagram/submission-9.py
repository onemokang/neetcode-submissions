class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) != len(t):
        #     return False

        # countS, countT = {}, {}
        # for i in range(len(s)):
        #     countS[s[i]] = 1 + countS.get(s[i], 0)
        #     countT[t[i]] = 1 + countT.get(t[i], 0)
        # return countS == countT

        # first create an empty list of lenght 26
        # then loop through the strings s and t
        # for each char in s and t, 
        # ord of the char MINUS ord of 'a'
        # this will indicate which char it is, for example c would be ord(c) - ord(a) = 2,
        # and index 2 in the array of 26 length would be where c would go
        # add 1 for s and subtract 1 to the same array
        # ideally the end result should be array full of zeros if anagram

        if len(s) != len(t):
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        for val in count:
            if val != 0:
                return False
        return True