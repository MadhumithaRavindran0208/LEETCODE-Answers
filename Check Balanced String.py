class Solution(object):
    def isBalanced(self, num):
        odd,even=0,0
        n=len(num)
        for i in range (0,n-1,2):
            even+=int(num[i])
            odd+=int(num[i+1])
        if n%2==1:even+=int(num[-1])
        return odd==even