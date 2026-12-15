class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute force
        # max_volume = 0
        # for i in range(len(heights)):
        #     for j in range(i+1, len(heights)):
        #         h = min(heights[i], heights[j])
        #         volume = (j - i) * h
        #         if volume > max_volume:
        #             max_volume = volume
        # return max_volume    

        max_volume = 0
        l, r = 0, len(heights) - 1

        while l < r:
            h = min(heights[r], heights[l])
            volume = (r - l) * h
            max_volume = max(volume, max_volume)
            if heights[r] > heights[l]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                r -=1
        return max_volume
        
        
