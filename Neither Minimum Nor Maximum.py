class Solution(object):
    def findNonMinOrMax(self, nums):
        nums=list(set(nums))
        if len(nums)<3:return -1
        else:
            nums.sort()
            return nums[1]
class Solution(object):
    def findNonMinOrMax(self, nums):
        nums.sort()
        mini=nums[0]
        maxi=nums[-1]
        for i in nums:
            if i!=mini and i!=maxi:return i
        return -1