class Solution(object):
    def deleteMiddle(self, head):
        i=0
        h=head
        while h:
            i+=1
            h=h.next
        i/=2
        h=head
        dummy=ListNode(0)
        d=dummy
        for j in range(i):
            d.next=ListNode(h.val)
            d=d.next
            h=h.next
        h=h.next
        while h:
            d.next=ListNode(h.val)
            d=d.next
            h=h.next
        return dummy.next
class Solution(object):
    def deleteMiddle(self, head):
        i=[]
        h=head
        while h:
            i.append(h.val)
            h=h.next
        n=len(i)
        dummy=ListNode(0)
        d=dummy
        for j in range(n/2):
            d.next=ListNode(i[j])
            d=d.next
        for j in range(n/2+1,n):
            d.next=ListNode(i[j])
            d=d.next
        return dummy.next
class Solution(object):
    def deleteMiddle(self, head):
        if not head.next:
            return None
        slow = head
        fast = head
        prev = None
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        prev.next = slow.next
        return head