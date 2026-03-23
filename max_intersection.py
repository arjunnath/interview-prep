'''
    Max intersection :
    Given a set of number intervals : [ low..high]
    Return a number/integer that overlaps the maximum number of intervals
'''

test_lists = [
    [ (-50, -45), (0 , 7) , (9, 20), (-30, 1), (5, 15), (3, 20), (100, 200), (110, 120) ],

]

def is_overlap(tuple_a , tuple_b) -> bool :
    if (tuple_b[0] <= tuple_a[-1] <= tuple_b[-1]) or (tuple_b[0] <= tuple_a[0] <= tuple_b[-1]) :
        return True
    if (tuple_a[0] <= tuple_b[-1] <= tuple_a[-1]) or (tuple_a[0] <= tuple_b[0] <= tuple_a[-1]) :
        return True
    return False
    

def find_max_intersection(interval_lst : list) :
    count = len(interval_lst)
    ctr = 0
    for i in range(count)  :
        for j in range(i, count) :
            ctr += 1
            if i == j :
                continue
            if is_overlap(interval_lst[i], interval_lst[j]) :
                print(f"Overlapping ranges : {interval_lst[i]}, {interval_lst[j]}")
            else :
                print(f"Non Overlapping : -- {interval_lst[i]}, {interval_lst[j]} --")
    print(f'iterations = {ctr}')
    return 0


for t in test_lists :
    print(find_max_intersection(t))
