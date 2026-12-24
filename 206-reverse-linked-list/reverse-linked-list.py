# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        temp=head
        prev,curr=None,None
        n=temp
        while n!=None:
            curr=n
            n=n.next
            curr.next=prev
            prev=curr
        return curr


            