class Solution(object):
    def processStr(self, s):
        final=""
        for i in s:
            if i.islower():final=final+i
            if i=="*" and len(final)>0:final=final[:-1]
            if i=="#":final=final*2
            if i=="%":final=final[::-1]
        return final