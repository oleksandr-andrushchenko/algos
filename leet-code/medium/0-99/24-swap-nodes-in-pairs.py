# Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying
# the values in the list's nodes (i.e., only nodes themselves may be changed.)

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        new_head = head.next
        previous = None

        while head and head.next:
            first = head
            second = head.next

            first.next = second.next
            second.next = first

            if previous:
                previous.next = second

            previous = first
            head = first.next

        return new_head
