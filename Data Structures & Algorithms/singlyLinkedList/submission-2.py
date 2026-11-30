
class ListNode:
    def __init__(self, value=0):
        self.value = value
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.size = 0
    
    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        p = self.head
        for i in range(index):
            p = p.next
        
        return p.value

    def insertHead(self, val: int) -> None:
        node = ListNode(val)
        node.next = self.head
        self.head = node
        self.size += 1

    def insertTail(self, val: int) -> None:
        if self.size == 0:
            self.insertHead(val)
            return 

        p = self.head
        while p.next:
            p = p.next
        p.next = ListNode(val)
        self.size += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index > self.size - 1:
            return False

        if index == 0:
            self.head = self.head.next
            self.size -= 1
            return True
        
        p = self.head
        for i in range(index - 1):
            p = p.next
        
        p.next = p.next.next
        self.size -= 1
        return True

    def getValues(self) -> List[int]:
        values = []

        p = self.head
        while p:
            values.append(p.value)
            p = p.next

        return values
        