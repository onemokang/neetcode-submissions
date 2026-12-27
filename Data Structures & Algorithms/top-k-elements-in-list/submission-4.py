class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # initialize a default dict for counter
        # key is each number and value counting how many each value appears
        # then initiailze an array with arrays inside of it
        # the index of the big array represents the count, and the values inside each small arrays is the actual numbers matching their counters
        # then loop through this array in the descending order, if length is equal to k then stop 

        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1
        
        array = [[] for i in range(len(nums) + 1)]

        for num, count in counter.items():
            array[count].append(num)
    
        res = []
        
        for i in range(len(array) - 1, 0, -1):
            for num in array[i]:
                res.append(num)
                if len(res) == k:
                    return res



        




        
        