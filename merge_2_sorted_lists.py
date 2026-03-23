# LeetCode #21. Merge Two Sorted Lists
#
# You are given the heads of two sorted linked lists list1 and list2.
# Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
# Return the head of the merged linked list.
# Example 1:
#     Input: list1 = [1,2,4], list2 = [1,3,4]
#     Output: [1,1,2,3,4,4]
#
# Example 2:
#     Input: list1 = [], list2 = []
#     Output: []
#
# Example 3:
#     Input: list1 = [], list2 = [0]
#     Output: [0]

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    # def __repr__(self):
    #     return f'{self.val} , {self.next}'

class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        l1 = list1
        l2 = list2
        head = ListNode()
        ret_ptr = head
        while (True):
            if l1 is None and l2 is not None:
                n = ListNode(l2.val)
                l2 = l2.next
            elif l1 is not None and l2 is None :
                n = ListNode(l1.val)
                l1 = l1.next
            elif l1 is not None and l2 is not None :
                if l1.val <= l2.val :
                    n = ListNode(l1.val)
                    l1 = l1.next
                elif l1.val > l2.val :
                    n = ListNode(l2.val)
                    l2 = l2.next
            else :
                break
            ret_ptr.next = n
            ret_ptr = ret_ptr.next
        return head.next

test_lists = [
    [ [0, 2, 3, 5], [1, 4, 6,10] ],
    # [ [-2, 1, 3, 6], [5, 7, 8, 9, 10, 12] ],
    # [ [-5, 0, 1, 1, 2, 3, 9, 10], [6, 8, 15] ],
]
# for lst in test_lists :
#     for lx in lst :
#         for i in range(len(lx)) :
#             print(lx[i])

# l1 = ListNode(val = -1, next = ListNode(val = 2, next=ListNode(val = 3, next = ListNode( val = 15, next = ListNode( val = 17, next = None)))))
# l2 = ListNode(val = 1, next = ListNode(val = 4, next=ListNode(val = 6, next = ListNode( val = 11, next = None))))

l1 = ListNode(val = -2, next = ListNode(val = 1, next=ListNode(val = 3, next = ListNode( val = 7, next = ListNode( val = 7, next = None)))))
l2 = ListNode(val = 1, next = ListNode(val = 5, next=ListNode(val = 7, next = ListNode( val = 10, next = ListNode( val = 12 , next = ListNode( val = 15 , next = None))))))


#test setup
# node_list = []
# for lst in test_lists :
#     for lx in lst :
#         for i in range(len(lx)) :
#             n = ListNode(lx[i])


node_list = [l1, l2]
# print(node_list)
for n in node_list :
    print(f"node : {n}")
    while True :
        print(f"node data: {n, n.val, n.next}")
        n = n.next
        if n is None :
            break


s = Solution()
n = s.mergeTwoLists(node_list[0], node_list[1])
# print(f"Returned merged list head: {n, n.val, n.next.val, n.next.next.val, n.next.next.next.val}")

#print(f"n.next, n.next.next: {n.next, n.next.val, n.next.next.val}")

while True :
    print(f'node val : {n.val}')
    if n.next:
        n = n.next
    else :
        break


# for t in test_lists :
#     print(f'Input sorted lists {t}, Output merged sorted list: {s.mergeTwoLists(node_list[0], node_list[1])}')
