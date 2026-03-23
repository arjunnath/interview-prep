# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        if head.next is None :
            return head
        curr = head
        scan = head
        while curr is not None :
            scan = curr
            while scan is not None :
                if scan.val == curr.val :
                    scan = scan.next
                else :
                    break
            curr.next = scan
            curr = curr.next
        return head

        # while True :
        #     # print(f' curr.val = {curr.val}')
        #     if curr.next is not None :
        #         scan = curr
        #         while scan.val == curr.val :
        #             print(f'curr val = {curr.val}, scan.val = {scan.val}')
        #             scan = scan.next
        #         curr.next = scan
        #     else :
        #         break
        #     curr = curr.next


list1 = ListNode(val = 0, next = ListNode(val = 0, next = (ListNode(val = 1 , next = ListNode(val = 1, next = ListNode(val = 2, next = ListNode( val = 5 , next = ListNode( val = 5, next = ListNode(val = 6 , next = None)))))))))

list2 = ListNode(val = 1, next= ListNode(val = 1, next = ListNode(val = 2, next = ListNode( val = 3, next = ListNode(val = 3 , next = None)))))

mylist = list1
while mylist is not None :
    print(mylist.val)
    mylist = mylist.next

s = Solution()
retlist = s.deleteDuplicates(list1)

print('---- output ----')

while retlist is not None :
    print(retlist.val)
    retlist = retlist.next
