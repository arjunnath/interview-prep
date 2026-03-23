# 560. Subarray Sum Equals K
#
# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.
# A subarray is a contiguous non-empty sequence of elements within an array.
#
# Example 1:
#     Input: nums = [1,1,1], k = 2
#     Output: 2
#
# Example 2:
#     Input: nums = [1,2,3], k = 3
#     Output: 2
#
# Constraints:
#     1 <= nums.length <= 2 * 104
#     -1000 <= nums[i] <= 1000
#     -107 <= k <= 107

#    def subarraySum(self, nums: List[int], k: int) -> int:

def subarraySum_cache(nums: list, k: int) -> int:
    numslen = len(nums)
    if numslen < 1 :
        return 0
    cache = {}
    ctr = 0
    for i in range(numslen) :
        if (0, i) in cache :
            x = cache[ (0, i) ]
            #print(f'hit {0,i}')
        else :
            x = sum(nums[0:i])
            cache[ (0, i) ] = x
            #print(f'miss {0,i}')

        for j in range(i + 1, numslen+1) :
            if (0, j) in cache :
                y = cache[ (0, j) ]
                #print(f'hit {0,j}')
            else :
                y = sum( nums[0:j] )
                cache[ (0, j) ] = y
                #print(f'miss {0,j}')
            listsum = y - x
            #print(f'i, j : {i, j}, y = {y}, x = {x}, listsum = {listsum}')
            # listsum = sum( nums[i:j])
            #print(f" i , j : {i}, {j}, sum : {listsum}")
            if listsum == k:
                ctr += 1
    # print(f'cache : {cache}')
    return ctr


def subarraySum_pfsum_w_map(nums: list, k: int) -> int:
    numslen = len(nums)
    if numslen < 1 :
        return 0
    # Create prefix sum array with nums
    # and a prefix lookup map with occurrence count
    pfx_map = {0:1}
    runningsum = 0
    ctr = 0
    for num in nums :
        runningsum += num
        if runningsum - k in pfx_map :
            ctr += pfx_map[ runningsum -k ]
        pfx_map[runningsum] = pfx_map.get(runningsum, 0) + 1
    return ctr


def subarraySum_prefixsum(nums: list, k: int) -> int:
    numslen = len(nums)
    if numslen < 1 :
        return 0
    #create prefix sum array with nums
    prefix = [0]
    for num in nums :
        prefix.append(prefix[-1] + num)
    ctr = 0
    for i in range(numslen) :
        for j in range(i + 1, numslen+1) :
            listsum = prefix[j] - prefix[i]
            if listsum == k :
                ctr += 1
    print(f'prefix sum cache : {prefix}')
    return ctr

# def subarraySum(nums: list, k: int) -> int:
#     numlen = len(nums)
#     if numlen < 1 :
#         return 0
#     lptr = 0 # left ptr
#     rptr = 0 # right ptr
#     ctr = 0
#     while ( True ) :
#         # print(f'nums list : {nums[lptr:rptr]}')
#         print(f'lptr, rptr, {lptr}, {rptr}, {nums[lptr:rptr]}, sum : {sum(nums[lptr:rptr])}')
#         if lptr < rptr :
#             s = sum(nums[lptr:rptr])
#             if s < k :
#                 rptr += 1
#             elif s > k :
#                 lptr += 1
#             elif s == k :
#                 ctr += 1
#                 lptr += 1
#         else :
#             rptr += 1
#         if rptr >= numlen :
#             lptr += 1
#         if lptr > numlen and rptr > numlen :
#             break
#     return ctr


test_lists = [
    [ [], 1, 0] ,
    [ [1, 1, 1], 2, 2],
    [ [1, 2, 3], 3, 2],
    [ [1, 2, 3, 1, 2], 3, 3],
    [ [1] , 0, 0] ,
    [ [-1, -1 , 1], 0 , 1]
]


for t in test_lists :
    # print(f'input list: {t[0]}, k: {t[1]}, expected: {t[2]}, result : {subarraySum_pfsum_w_map(t[0], t[1])}')
    print(f'input list: {t[0]}, k: {t[1]}, expected: {t[2]}, result : {subarraySum_prefixsum(t[0], t[1])}')

#         [ 1, 1 ,2, 1, 3, 5 , 5 , 10] , k = 3
# prefx   [0, 1, 2, 4, 5, 8, 13, 18, 28]

# pfxmap { 0:1 , 2:1 , 4:1 , 8:1 , 13:1 , 18:1 , 28: 1} 