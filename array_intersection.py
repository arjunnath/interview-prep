#
#
# given two arrays with integers, return the intersection
#
#


def intersection(a :list, b: list) -> list :
    if not a or not b :
        return []
    
    nums1_map = {}
    nums2_map = {}
    ret_list = []
    for i in a :
        nums1_map[i] = 1
    for j in b :
        if j in nums1_map :
            nums2_map[j] = 1
    return list(nums2_map.keys())

    #print(f"elem map: {elem_map}, return list : {ret_list}")

def intersection_2(nums1: list, nums2: list) -> list:
    if not nums1 or not nums2 :
        return []
    nums_map = {}
    ret_list = []
    for i in nums1 :
        if i in nums_map :
            nums_map[i] += 1
        else :
            nums_map[i] = 1
    for j in nums2 :
        if j in nums_map :
            if nums_map[j] >= 1 :
                ret_list.append(j)
                nums_map[j] -= 1
    return ret_list


test_lists = [
    [ [0, 0, 5, 9 , 12, 1], [ 9, 1, 3], [9, 1] ],
    [ [-1, 15, 4 , 1, 1], [ 15, 8, 9, 10, 3], [15] ],
    [ [2, 2, 3, 3, 4, 5] , [2, 2] , [2]] ,
    [ [-1, 1, 2, 2, 3, 3, 4, 5, 5 ,5] , [-7, 2, 2, 0, 5, 5] , [2]] ,

]

for t in test_lists :
    print(f'input a: {t[0]}, input b: {t[1]}, output : {intersection_2( t[0], t[1])}')
