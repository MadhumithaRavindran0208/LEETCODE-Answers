class Solution(object):
    def findMissingElements(self, nums):
        nums.sort()
        final=[]
        for i in range(nums[0],nums[-1]):
            if i not in nums:final.append(i)
        return final
        