# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if head is None:
            return
        d=deque()
        temp=head
        while temp!=None:
            d.append(temp)
            temp=temp.next
        i=1
        temp=d.popleft()
        while d:
            if i%2==0:
                temp.next=d.popleft()
            else:
                temp.next=d.pop()
            temp=temp.next
            i+=1
        temp.next=None