class Solution(object):
    def oddEvenList(self, head):
        h=head
        odd=[]
        even=[]
        while h:
            odd.append(h.val)
            h=h.next
            if h:
                even.append(h.val)
                h=h.next
        h=head
        for i in odd+even:
            h.val=i
            h=h.next
        return head
class Solution(object):
    def oddEvenList(self, head):
        if not head or not head.next:return head
        odd=head
        even=head.next
        e=even
        while even and even.next:
            odd.next=even.next
            odd=odd.next
            even.next=even.next.next
            even=even.next
        odd.next=e
        return head