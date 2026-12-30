# Reorder List

## Problem to solve

The problem gives the head of a singly liked-list. The task is to reorder the
list so that the first node points to the last, then this one to the second, and
the second to the next-to-last and so on.

So if the original linked list was:

`1 -> 2 -> 3 -> 4`

The expected output is:

`1 -> 4 -> 2 -> 3`

## Challenges

As always with linked lists, the most challenging aspect is to understand and
handle the pointers that reference the nodes of the linked list.

It is helpful to have in mind that linked lists are but a handful of nodes
connected by references to memory. This allows to create several pointers to
traverse the list independently. However, one must remember that a change in
each of the node's next pointer will affect the list itself and therefore all
references to it, precisely because they point to a place in memory, they don't
hold the value itself.

Things can get complicated when it is necessary to keep many different pointer
references for the operations, like storing the next reference before modifying
it in order not to lose the rest of the list. The operations are easy because
mostly they are just saving and reassigning references, the hard part is to
really understand and remember what each of those pointers represent and what
they reference at any moment.

## Approach

### Stack

My first approach was to use a stack to save the nodes from first to last. Then
I'd just have to pop from said stack to get the last element of the list, whilst
traversing the list from first to last again and changing the references as
necessary. The algorithm stops when the stack is empty (though I think that
couldn't happen, but anyway) or when both the next element in the list and the
element popped from the stack are the same, because that means all elements were
visited and the list is ordered as it should.

It works. Time-wise it is approximately O(2n) because the list is traversed once
when filling the stack and then again for the reoder. However it is O(n) in
space, because the stack stores the whole list.

### In place

The second approach, and conceptually more challenging, is to divide the list in
two halves, reverse the references in the second half and then traverse both at
the same time whilst arranging the references.

First, a slow and fast pointer technique is used to find the middle of the list.
The slow pointer advances by one each step, whilst the fast pointer does so by
two. When the fast pointer is null or the last element, the slow pointer rests
at the half of the list.

Then the second step is reversing the references in the second half of the list
(starting from the next node after slow). After doing so, there is a pointer at
the head of the list, and one at the tail.

Lastly, both halves of the list are traversed and the references are arranged as
the problem requires. The algorithm stops when either the head or tail pointers
are equal to a temp pointer that holds the reference to the preserved node of
the original list (the one that is stored in order not to lose it), because at
that point we know that all nodes were visited.

In theory it should be a better solution. Time-wise it should be something like
O(n/2 + n/2 + n/2) = O(3n/2) because half of the list is traversed when finding
the middle, half is traversed when reverting the second half, and as the two
halves are later traversed at the same time until the middle, also a half of n.
Space-wise is O(1).
