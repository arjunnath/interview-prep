# Leetcode #88. Merge Sorted Array
#
# You are given two integer arrays nums1 and nums2, sorted in non-decreasing order, and two integers m and n, representing the number of elements in nums1 and nums2 respectively.
# Merge nums1 and nums2 into a single array sorted in non-decreasing order.
# The final sorted array should not be returned by the function, but instead be stored inside the array nums1. To accommodate this, nums1 has a length of m + n, where the first m elements denote the elements that should be merged, and the last n elements are set to 0 and should be ignored. nums2 has a length of n.
#
#  Example 1:
#     Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
#     Output: [1,2,2,3,5,6]
#     Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
#     The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.
#
# Example 2:
#     Input: nums1 = [1], m = 1, nums2 = [], n = 0
#     Output: [1]
#     Explanation: The arrays we are merging are [1] and [].
#     The result of the merge is [1].
#
# Example 3:
#     Input: nums1 = [0], m = 0, nums2 = [1], n = 1
#     Output: [1]
#     Explanation: The arrays we are merging are [] and [1].
#     The result of the merge is [1].
#     Note that because m = 0, there are no elements in nums1. 
#     The 0 is only there to ensure the merge result can fit in nums1.

def merge(nums1: list, m: int, nums2: list, n: int) -> None:
    idx1 = 0
    idx2 = 0
    tmp_list = []

    if not nums1 and nums2 :
        return nums2
    elif nums1 and not nums2 :
        return nums1
    while (True) :
        if idx1 < m and idx2 < n :
            if nums1[idx1] < nums2[idx2]:
                tmp_list.append(nums1[idx1])
                idx1 += 1
            elif nums2[idx2] < nums1[idx1]:
                tmp_list.append(nums2[idx2])
                idx2 += 1
            else : # both equal
                tmp_list.append(nums1[idx1])
                idx1 += 1
                tmp_list.append(nums2[idx2])
                idx2 += 1
        elif idx1 < m and idx2 >= n:
            tmp_list.append(nums1[idx1])
            idx1 += 1
        elif idx1 >= m and idx2 < n:
            tmp_list.append(nums2[idx2])
            idx2 += 1
        elif idx1 >= m and idx2 > n:
            tmp_list.append(nums1[idx1])
            idx1 += 1
        else : # idx > m and idx2 > n
            break
    # print(f"tmp list: {tmp_list}")
    # copy tmp_list into nums1 in-place
    nums1[:len(tmp_list)] = tmp_list[:len(tmp_list)]
    return nums1


test_lists = [
    [ [1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3 ] ,
    [ [1], 1, [], 0 ] ,
    [ [2,0], 1, [1], 1 ] ,

]

for t in test_lists :
    merge(t[0], t[1], t[2], t[3])
    print(f'Result array: {t[0]}')
