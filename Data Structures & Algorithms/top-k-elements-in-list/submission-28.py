class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # initialize a counter dic so the key is each num and the value is counter
        # then initialize for loop and a list of length len(nums) + 1 with each element being empty array, reason being that the the first box would be of index 0 and last box of index len(nums)
        # because the index will represent the counter, like a number can appear up to len(nums) times
        # each value/element [] will have the actual keys from the dict appended to it. 
        # then do a double for loop, going through the above list in the reverse order, and then the inner loop going through each element
        # initialize a res [] and append each element until the len is equal to target

        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1

        sorted_array = [[] for i in range(len(nums) + 1)]
        for num, count in counter.items():
            sorted_array[count].append(num)

        res = []
        for i in range(len(sorted_array) - 1, 0, -1):
            for num in sorted_array[i]:
                res.append(num)
                if len(res) == k:
                    return res
