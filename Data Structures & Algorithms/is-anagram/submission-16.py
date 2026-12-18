class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ### easy solution but O(nlogn)
        # return sorted(s) == sorted(t)

        ### use hash map to search O(n)
        # count_for_s = defaultdict(int)
        # count_for_t = defaultdict(int)

        # for c in s:
        #     count_for_s[c] += 1
        # for c in t:
        #     count_for_t[c] += 1
        
        # return count_for_s == count_for_t

        ### Using ord
        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1 
        
        return count == [0] * 26 




        

        