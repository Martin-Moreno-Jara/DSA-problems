# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        node_stack = []
        p = head
        while p and p.next:
            node_stack.append(p)
            p = p.next
        tail = p
        cur = head

        next_n = ListNode(1)
        prev_n = ListNode(2)

        while next_n != prev_n and node_stack:
            if cur.next == tail:break
        
            next_n = cur.next
            cur.next = tail
            prev_n = node_stack.pop()
            prev_n.next = None
            tail.next = next_n
            cur = next_n
            tail = prev_n
            
    