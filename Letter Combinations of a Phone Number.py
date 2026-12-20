from itertools import product
class Solution(object):
    def letterCombinations(self, digits):
        r=[]
        num={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        digits=list(digits)
        n=len(digits)
        num1=[]
        for i in digits:
            num1.append(num[i])
        for i in product(*num1):
            r.append("".join(i))
        return r
        