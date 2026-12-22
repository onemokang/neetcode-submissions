class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use the alphabet array 
        # go through the strs, then for each one set the key as the alphabet array and the values as the actual word
        # since hash map keys cant be list maybe use tuple? idk we'll see

        anagram = defaultdict(list)

        for str in strs:
            alphabet_arr = [0] *26

            for c in str:
                alphabet_arr[ord(c)-ord('a')] += 1
            
            anagram[tuple(alphabet_arr)].append(str)
        
        return list(anagram.values())