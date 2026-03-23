# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        if head is None or head.next is None :
            return head
        stack = []
        curr = head
        while curr is not None :
            stack.append(curr)
            curr = curr.next
        head = stack.pop()
        curr = head
        while stack :
            curr.next = stack.pop()
            curr = curr.next
        curr.next = None
        return head


    def reverseList_pointers(self, head: ListNode) -> ListNode:
        if head is None or head.next is None :
            return head
        curr = head
        prev = None
        #ptr = head
        while head.next is not None :
            head = head.next
            curr.next = prev
            prev = curr
            curr = head
        head.next = prev
        return head
    
    def reverseList_recursive(self, head: ListNode) -> ListNode:
        if head.next is None :
            return head
        curr = head
        prev = None

         

test_lists = [
    ListNode(val = 0, next = ListNode(val = 0, next = (ListNode(val = 1 , next = ListNode(val = 1, next = ListNode(val = 2, next = ListNode( val = 5 , next = ListNode( val = 5, next = ListNode(val = 6 , next = None))))))))),

    ListNode(val = 1, next= ListNode(val = 2, next = ListNode(val = 2, next = ListNode( val = 3, next = ListNode(val = 4 , next = None))))),

    ListNode(val = -1, next= ListNode(val = 1, next = ListNode(val = 1, next = ListNode( val = 1, next = ListNode(val = 3 , next = ListNode(val = 9 , next = None)))))),

    ListNode(val = 2 , next = None),

    ListNode(val = 2 , next = ListNode( val = 2, next = None)),

    ListNode(val = 2 , next = ListNode( val = 2, next = ListNode( val = 2 , next = None))),
]


for ll in test_lists :
    mylist = ll
    print('\n---- input list ----')
    while mylist is not None :
        print(mylist.val , end = ' ')
        mylist = mylist.next
    print('\noutput :')
    s = Solution()
    retlist = s.reverseList_pointers(ll)
    while retlist is not None :
        print(retlist.val, end = ' ')
        retlist = retlist.next
print('\n---- done ----')

