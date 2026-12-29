class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # inds = {}

        # for i, n in enumerate(nums):

        #     inds[n] = i

        # for j,n in enumerate(nums):

        #     if target - n in inds and j != inds[target - n]:
        #         return [j, inds[target - n]]

        prevMap = {}

        for i, n in enumerate(nums):
            diff = target - n 

            if diff in prevMap:

                return [prevMap[diff], i]
            
            prevMap[n] = i