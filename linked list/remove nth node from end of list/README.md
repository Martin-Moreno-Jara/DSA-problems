# remove nth node from end of list

## Problem to solve

Given a singly linked-list, the task is to remove the nth node couting from the end of the list backwards. So if it asks to remove n=1 it means to remove the last node, n=2 means the node before the last and so on.

## Challenges
- It is very challenging and tricky when they ask you to do something starting or with reference to the end of the list because the last element of linked-lists can't be accessed directly, but must be traversed somehow.

## Approaches

### 1. Stack

The first solution that came to mind. Not the fanciest, but it works. 

First, store all the nodes in a stack, then reverse it, so I can remove the element more straightforward. There is one edge case when the list contains only one element. In that case, it should return None directly.

The idea is to then traverse the stack and compare the index of the nodes with the given index to remove, when they coincide, activate a flag so the next loop it enters a if block where it adjusts the pointer reference and breaks the loop.

```Python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if not head or not head.next:
            return None
        stack = []
        p = head
        while p:
            stack.append(p)
            p = p.next

        stack.reverse()      
        n_afer = None
        found = False


        if n == len(stack):
            return head.next

        
        for i in range(len(stack)):
            cur_i = i + 1 
            if found:
                stack[i].next = n_after
                break
            if cur_i == n:
                n_ref = stack[i]
                n_after = stack[i].next if stack[i].next else None
                found = True
                continue
            

        return head  
        
```