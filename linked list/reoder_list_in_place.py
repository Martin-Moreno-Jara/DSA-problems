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
        head_dummy = head
        slow = head
        fast = head.next

        # getting to the middle of the list with slow and fast pointers

        while fast and fast.next:
            if slow.next: 
                slow = slow.next
            else: return slow
             
            if fast.next and fast.next.next:
                fast = fast.next.next

        # reversing the latter part of the list
        print(f"slow: {slow}")

        cur = slow.next
        aux = None
        save = cur.next

        while cur and cur.next:
            cur.next = aux
            aux = cur
            cur = save
            save = save.next if save and save.next  else None
            cur.next = aux
        
        print(cur)
        
        