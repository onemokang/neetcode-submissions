class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        look_up = defaultdict(int)

        for index, value in enumerate(nums):
            difference = target - value

            if difference in look_up:
                return [look_up[difference], index]
            else:
                look_up[value] = index


        