class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hash_map = defaultdict(list)

        # for s in strs:
        #     sorted_string = sorted(s)
        #     joined_string = ''.join(sorted_string)
        #     hash_map[joined_string].append(s)
        
        # return list(hash_map.values())

        res = defaultdict(list)
        for s in strs:
            counter = [0] * 26
            
            for c in s:
                counter[ord(c) - ord('a')] += 1
            res[tuple(counter)].append(s)
        
        return list(res.values())




        
        