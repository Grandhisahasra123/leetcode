# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp=head
        c=0
        while temp!=None:
            c+=1
            temp=temp.next
        temp=head
        req=c-n
        if req==0:
            return temp.next
        c=0
        while temp!=None and c+1!=req:
            c+=1
            temp=temp.next
        temp.next=temp.next.next
        return head
