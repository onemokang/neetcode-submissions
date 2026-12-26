class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i, num in enumerate(nums):
            # if a is a positive num, the numebers after cannot add up to a negative number, since the arr is sorted
            if num > 0:
                break
            # duplicate - need i > 0, otherwise num == nums[-1], which is the last element of the array
            if i > 0 and num == nums[i - 1]:
                continue
            
            l, r = i + 1, len(nums) - 1

            while l < r:
                curr_sum = num + nums[l] + nums[r]
                
                if curr_sum == 0:
                    res.append([num, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif curr_sum < 0:
                    l += 1
                elif curr_sum > 0:
                    r -=1
        return res