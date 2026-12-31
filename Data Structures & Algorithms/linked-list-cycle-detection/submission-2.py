# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        def check(slowptr, fasterptr):
            if not fasterptr or not fasterptr.next:
                return False

            slowptr = slowptr.next
            fasterptr = fasterptr.next.next

            if slowptr is fasterptr:
                return True
            
            return check(slowptr, fasterptr)
        return check(head, head)