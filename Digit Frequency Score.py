class Solution(object):
    def digitFrequencyScore(self, n):
        d={}
        c=0
        for i in str(n):
            d[i]=d.get(i,0)+1
        for i in d:
            c+=int(i)*d[i]
        return c
class Solution(object):
    def digitFrequencyScore(self, n):
        c=0
        for i in str(n):
            c+=int(i)
        return c