# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        if l1 is None or l1 is None:return l1 or l2
        head=ListNode(-1)
        temp=head
        carry=0

        while l1 or l2:
            sum=carry+(l1.val if l1 else 0)+(l2.val if l2 else 0)
            temp.next=ListNode(sum%10)
            temp=temp.next
            carry=sum//10
            if l1:l1=l1.next
            if l2:l2=l2.next
        if carry:
            temp.next=ListNode(carry)
        return head.next

        