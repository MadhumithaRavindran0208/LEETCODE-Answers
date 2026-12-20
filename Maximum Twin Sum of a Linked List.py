class Solution(object):
    def pairSum(self, head):
        h=head
        hh=[]
        while h:
            hh.append(h.val)
            h=h.next
        n=len(hh)
        r=0
        for i in range(n//2):
            r=max(r,hh[i]+hh[(n-1-i)])
        return r
        