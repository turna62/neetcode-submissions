# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy=ListNode(None)
        prev=dummy
        prev.next=head
        count=0
        current=head
        while current is not None:
            count+=1
            current=current.next
        ind=count-n+1 # 1 based index of target item
        # if ind==1: # edge case for first item removal
        #     return head.next
        head1=head
        while head1 is not None:
            ind-=1
            if ind==0:
                prev.next=head1.next
                break
            prev=head1
            head1=head1.next
        return dummy.next

        