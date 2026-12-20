class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity

        self.left = Node(0,0)
        self.right = Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left
        
    def get(self, key: int) -> int:
        val = -1
        if key in self.cache:
            #Get the value
            keyNode = self.cache[key]
            val = keyNode.val
            #Update its frequency
            self.remove(keyNode)
            self.insert(keyNode)
        return val
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        newNode = Node(key, value)
        self.cache[key] = newNode
        self.insert(newNode)

        if len(self.cache) > self.cap:
            LRU = self.right.prev
            self.remove(LRU)
            del self.cache[LRU.key]
    
    def insert(self, node) -> None:
        prevNode, nextNode = self.left, self.left.next
        nextNode.prev = node
        prevNode.next = node
        node.next, node.prev = nextNode, prevNode

    
    def remove(self, node) -> None:
        prevNode, nextNode = node.prev, node.next
        prevNode.next = nextNode
        nextNode.prev = prevNode
        node.next, node.prev = None, None
        

        
