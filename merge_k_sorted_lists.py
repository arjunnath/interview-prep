# Leetcode #23. Merge k Sorted Lists

# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.
# Merge all the linked-lists into one sorted linked-list and return it.

# Example 1:
#     Input: lists = [[1,4,5],[1,3,4],[2,6]]
#     Output: [1,1,2,3,4,4,5,6]
#     Explanation: The linked-lists are:
#     [
#     1->4->5,
#     1->3->4,
#     2->6
#     ]
#     merging them into one sorted linked list:
#     1->1->2->3->4->4->5->6
#
# Example 2:
#     Input: lists = []
#     Output: []
#
# Example 3:
#     Input: lists = [[]]
#     Output: []

# def mergeKLists(lists: list) -> list:
#     ret_list = []
#     num_lists = len(lists)
#     idx = 0
#     while idx < num_lists :
#         lst_a = lists[idx]
#         lst_b = lists[idx+1]
#         lst_a_len = len(lst_a)
#         lst_b_len = len(lst_b)
#         for i in range(max(lst_a_len, lst_b_len)) :
#             x = lst_a[i] if i < lst_a_len else None
#             y = lst_b[i] if i < lst_b_len else None
#             if x is not None and y is not None :
#                 ret.append(min(x,y))
#             elif x is None :
#                 ret.append(y)
#             elif y is None :
#                 ret.append(x)

def merge_k_lists(lists: list) -> list :
    from heapq import heapify, heappop
    tmp_list = []
    ret_list = []
    for l in lists :
        tmp_list.extend(l)
    heapify(tmp_list)
    while tmp_list :
        ret_list.append(heappop(tmp_list))
    return ret_list

test_lists = [
    ([0, 2, 3, 5], [1, 4, 6,10]),
    ([-2, 1, 3], [7, 9, 10], [6, 8, 12]),
    ([-5, 0, 1, 1,2], [0, 3, 9, 10], [6, 8, 15]),
]

l1 = ListNode(val = -12, next = ListNode(val = 1, next=ListNode(val = 3, next = ListNode( val = 7, next = ListNode( val = 7, next = None)))))
l2 = ListNode(val = 0, next = ListNode(val = 2, next=ListNode(val = 7, next = ListNode( val = 11, next = ListNode( val = 13 , next = ListNode( val = 15 , next = None))))))
l3 = ListNode(val = -2, next = ListNode(val = 5, next=ListNode(val = 7, next = ListNode( val = 10, next = ListNode( val = 12 , next = ListNode( val = 17 , next = None))))))
l4 = ListNode(val = 3, next = ListNode(val = 4, next=ListNode(val = 8, next = ListNode( val = 9, next = ListNode( val = 19 , next = ListNode( val = 21 , next = None))))))
l5 = ListNode(val = 1, next = ListNode(val = 4, next=ListNode(val = 31, next = ListNode( val = 55, next = None))))

for t in test_lists :
    print(f'Input sorted lists {t}, Output merged sorted list: {merge_k_lists(t)}')
