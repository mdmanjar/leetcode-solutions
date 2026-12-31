"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        last=None
        def dfs(head):
            nonlocal last
            while head and head.child is None:
                last=head
                head=head.next
            if head is None:return
            last=head
            next=head.next
            head.next=head.child
            head.child.prev=head
            head.child=None
            dfs(head)
            if next is None:return
            last.next=next
            next.prev=last
            dfs(last)
        dfs(head)
        return head
            
        