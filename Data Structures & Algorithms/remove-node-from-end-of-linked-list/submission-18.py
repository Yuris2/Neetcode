# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummyNode = ListNode()
        dummyNode.next = head

        ptr = head
        
        while ptr and n != 0:
            ptr = ptr.next
            n -= 1
        
        ptr2 = dummyNode

        while ptr:
            ptr = ptr.next
            ptr2 = ptr2.next

        ptr2.next = ptr2.next.next

        return dummyNode.next
        