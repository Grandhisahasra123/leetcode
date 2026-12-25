# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        curr=ListNode(0)
        temp=curr
        while(list1!=None and list2!=None):
            if list1.val<=list2.val:
                newnode=ListNode(list1.val)
                curr.next=newnode
                curr=newnode
                list1=list1.next
            else:
                newnode=ListNode(list2.val)
                curr.next=newnode
                curr=newnode
                list2=list2.next
        while list1!=None:
            newnode=ListNode(list1.val)
            curr.next=newnode
            curr=newnode
            list1=list1.next
        while list2!=None:
            newnode=ListNode(list2.val)
            curr.next=newnode
            curr=newnode
            list2=list2.next
        return temp.next