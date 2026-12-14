class Solution(object):
    def arrayPairSum(self, nums):
        a=0
        nums.sort()
        for i in range (0,len(nums),2):
            a+=nums[i]
        return a