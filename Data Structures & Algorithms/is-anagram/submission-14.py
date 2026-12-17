class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_hash_map = defaultdict(int)
        t_hash_map = defaultdict(int)

        for char in s:
            s_hash_map[char] += 1
        for char in t:
            t_hash_map[char] += 1
        
        # if s_hash_map == t_hash_map:
        #     return True
        # else:
        #     return False

        return s_hash_map == t_hash_map



