from typing import List

class ListNode:
    def __init__(self, val: int, next_node: 'ListNode' = None):
        self.val = val
        self.next = next_node

class LinkedList:
    def __init__(self):
        # Dummy node to simplify edge cases at index 0
        self.head = ListNode(-1)

    def get(self, index: int) -> int:
        cur = self.head.next
        while cur and index > 0:
            cur = cur.next
            index -= 1
        return cur.val if cur else -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val, self.head.next)
        self.head.next = new_node

    def insertTail(self, val: int) -> None:
        walk = self.head
        while walk.next:
            walk = walk.next
        walk.next = ListNode(val)

    def remove(self, index: int) -> bool:
        if index < 0:
            return False
        cur = self.head
        while cur and index > 0:
            cur = cur.next
            index -= 1
        
        # Ensure both the predecessor (cur) and target node (cur.next) exist
        if cur and cur.next:
            cur.next = cur.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        res = []
        cur = self.head.next
        while cur:
            res.append(cur.val)
            cur = cur.next
        return res
