from itertools import combinations
class Solution(object):
    def subsetsWithDup(self, nums):
        n=len(nums)
        final=[[]]
        for i in range(1,n+1):
            for j in sorted(combinations(nums,i)):
                j=sorted(j)
                if j not in final:final.append(j)
        return final