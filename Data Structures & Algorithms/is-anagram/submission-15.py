class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # s_hash_map = defaultdict(int)
        # t_hash_map = defaultdict(int)

        # for char in s:
        #     s_hash_map[char] += 1
        # for char in t:
        #     t_hash_map[char] += 1

        # return s_hash_map == t_hash_map

        empty = [0] * 26
        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        if count == empty:
            return True
        else:
            return False



