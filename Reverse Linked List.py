class Solution(object):
    def reverseList(self, head):
        h=head
        l=[]
        while h:
            l.append(h.val)
            h=h.next
        h=head
        for i in l[::-1]:
            h.val=i
            h=h.next
        return head
        