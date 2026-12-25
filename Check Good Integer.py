class Solution(object):
    def checkGoodInteger(self, n):
        a=0
        a1=0
        for i in str(n):
            i=int(i)
            a+=i**2
            a1+=i
        return (a-a1>=50)
class Solution(object):
    def checkGoodInteger(self, n):
        a=0
        a1=0
        while n>0:
            digit=n%10
            a+=digit**2
            a1+=digit
            n//=10
        return (a-a1>=50)