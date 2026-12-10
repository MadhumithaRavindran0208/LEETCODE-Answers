class Solution(object):
    def sortSentence(self, s):
        l=s.split(" ")
        final=[]
        d={}
        for i in l:
            d[i[-1]]=i[:-1]
        for i in sorted(d):
            final.append(d[i])
        return " ".join(final)