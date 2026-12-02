class Solution(object):
    def findPeaks(self, mountain):
        l=[]
        for i in range(1,len(mountain)-1):
            if mountain[i-1]<mountain[i] and mountain[i+1]<mountain[i]:l.append(i)
        return l
class Solution(object):
    def findPeaks(self, mountain):
        l=[]
        for i in range(1,len(mountain)-1):
            if mountain[i-1]<mountain[i] and mountain[i+1]<mountain[i]:l.append(i)
        return l

        