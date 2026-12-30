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
        if not head or not head.next:
            return head
        head_dummy = head
        slow = head
        fast = head.next

        # getting to the middle of the list with slow and fast pointers

        while fast and fast.next:
            if slow.next: 
                slow = slow.next
            else: 
                return slow

            fast = fast.next.next

        # reversing the latter part of the list
        #print(f"slow: {slow}")

        cur = slow.next
        aux = None
        saved = cur.next

        #print(f"cur: {cur}, aux: {aux}, saved: {saved}")

        while True:
            cur.next = aux
            aux = cur
            cur = saved
            if not saved: break
            saved = saved.next
        
            
        # joining both parts
        start = head_dummy
        end = aux
        tmp = None

        #print(f"beginning: {start}\nend: {end}")

        while start != tmp or end != tmp:
            tmp = start.next
            start.next = end
            start = tmp
            if end:
                tmp = end.next
                end.next = start
                end = tmp
            else:
                break

        #print(head)