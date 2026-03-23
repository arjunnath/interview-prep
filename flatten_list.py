#
# Flatten a given list.
# Example : [23, 54, ['a', 'b', 'c'], 15, 0 ] ---> [23, 54, 'a', 'b', 'c', 15, 0]
#

test_list =  [ 
    None,
    [],
    ['a', 'b', 'c'] ,
    [[[[[[[[[[[0]]]]]]]]]],1] ,
    [0 , 1, [[[[[2]]]]], [], 3] ,
    [10, 20, 30, 40, [50, 60, 70], 0, 1, 2] ,
    [10, 20, 30, 40, [100, 160, 170, ['a', 'b', 'c']], 3, 2, 1] ,
    [1,2,3,4,[5,6,7,8,[9,10,11, 12, [13,14]]], 15, 16, [17], 18] ,
]


'''
    Recursive flatten list
'''
def flatten_list(l :list) -> list :
    if l is None or l == []:
        return []
    ret_list = []
    for i in l :
        if isinstance(i, list) :
           ret_list.extend( flatten_list(i) )
        else :
            ret_list.append(i)
    return ret_list


'''
    Non-recursive, iterative flatten list
'''
def iter_flatten(lst : list) -> list :
    if lst is None or lst == [] :
        return []
    inp_list = lst
    ret_list = []    
    chk_flag = False
    while (True) :
        for i in inp_list :
            if isinstance(i, list) :
                ret_list = ret_list + i
            else :
                ret_list = ret_list + [i]

        for j in ret_list :
            if isinstance(j, list) :
                # Still contains list
                chk_flag = True
                inp_list = ret_list
                break
        if chk_flag :
            chk_flag = False
            ret_list = []
            continue
        break
    return ret_list

'''
    Non-recursive, iterative flatten list using extend() and append()
    and using sub-function to check if lists are nested
'''
def iter_flatten_simple(lst :list) -> list :
    if lst is None or lst == [] :
        return []
    
    # if any element is a list return True
    def check_sublist(l :list) -> bool :
        for i in l :
            if isinstance(i, list) :
                return True
        return False
    
    inp_list = lst
    tmp_list = []
    while (check_sublist(inp_list)):
        for i in inp_list :
            if isinstance(i, list) :
                tmp_list.extend(i)
            else :
                tmp_list.append(i)
        inp_list = tmp_list
        tmp_list = []
    return inp_list


print("------ Recursive flatten list ------")
for t in test_list :
    print(t,'--->', flatten_list(t))

print("------ Iter flatten ------")
for t in test_list :
    print(t,'--->', iter_flatten(t))

print("------ Iter flatten simple, using extend() and append() ------")
for t in test_list :
    print(t,'--->', iter_flatten_simple(t))

