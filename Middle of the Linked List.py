class Solution(object):
    def middleNode(self, head):
        h=head
        i=0
        while h:
            i+=1
            h=h.next
        i//=2
        h=head
        while i>0:
            i-=1
            h=h.next
        return h
        