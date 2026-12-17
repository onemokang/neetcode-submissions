class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {}
        # key: num, val: index

        for i, num in enumerate(nums):
            difference = target - num
            if difference in counter:
                return [counter[difference], i]
            counter[num] = i
        

            
        