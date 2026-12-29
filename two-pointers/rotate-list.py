# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        list_len = 0
        curr = head
        while curr:
            list_len += 1
            curr = curr.next
        if list_len == 0 or list_len == 1:
            return head
        k %= list_len
        if k == 0:
            return head
        k = list_len - k
        first_answer = head
        for i in range(k):
            prev = first_answer
            first_answer = first_answer.next

        prev.next = None
        second_answer = first_answer
        while second_answer.next != None:
            second_answer = second_answer.next
        second_answer.next = head
        return first_answer