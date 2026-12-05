class Solution(object):
    def rotateRight(self, head, k):
        h=head
        l=[]
        while h:
            l.append(h.val)
            h=h.next
        n=len(l)
        if k==0 or n==0 or k%n==0:return head
        h=head
        k=k%n
        l=l[-k:]+l[:-k]
        for i in range (n):
            h.val=l[i]
            h=h.next
        return head