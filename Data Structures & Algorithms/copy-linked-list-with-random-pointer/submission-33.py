"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToNew = {}
        ptr = head

        while ptr:
            copy = Node(ptr.val)
            oldToNew[ptr] = copy
            ptr = ptr.next
        
        ptr = head
        while ptr:
            copy = oldToNew[ptr]
            copy.next = oldToNew.get(ptr.next)
            copy.random = oldToNew.get(ptr.random)
            ptr = ptr.next

        return oldToNew.get(head)
        