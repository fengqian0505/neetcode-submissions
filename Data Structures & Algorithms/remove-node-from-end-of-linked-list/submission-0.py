# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head

        fast, remove_node_prev = dummy, dummy
        for _ in range(n + 1):
            fast = fast.next

        while fast and fast:
            fast = fast.next
            remove_node_prev = remove_node_prev.next
        
        if remove_node_prev and remove_node_prev.next:
            remove_node_prev.next = remove_node_prev.next.next

        return dummy.next
        