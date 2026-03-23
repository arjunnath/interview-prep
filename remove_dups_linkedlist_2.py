# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        if head is None :
            return None
        if head.next is None :
            return head
        curr = head
        candidate_map = {}
        while curr is not None :
            if curr.val not in candidate_map :
                candidate_map[curr.val] = 1
            else :
                candidate_map[curr.val] += 1
            curr = curr.next
        print(candidate_map)
        dummyhead = ListNode(next = head)
        curr = dummyhead
        prev = dummyhead
        # initial step
        curr = curr.next
        while curr.next is not None :
            if candidate_map[curr.val] > 1 :
                curr = curr.next
            elif candidate_map[curr.val] == 1 :
                prev.next = curr
                prev = prev.next
                curr = curr.next
        # now do tail end adjustments
        if curr.next is None :
            if candidate_map[curr.val] > 1 :
                prev.next = curr.next
                curr = curr.next
        prev.next = curr
        return dummyhead.next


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
    retlist = s.deleteDuplicates(ll)
    while retlist is not None :
        print(retlist.val, end = ' ')
        retlist = retlist.next
print('\n---- done ----')

