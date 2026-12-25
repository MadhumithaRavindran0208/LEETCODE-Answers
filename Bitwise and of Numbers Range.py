class Solution(object):
    def rangeBitwiseAnd(self, left, right):
        a=0
        while left!=right:
            left>>=1
            right>>=1
            a+=1
        return left<<a
        