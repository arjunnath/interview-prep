'''
    Max intersection :
    Given a set of number intervals : [ low..high]
    Return a number/integer that overlaps (intersects) the maximum number of intervals
'''


## [ [l, h], [l, h], .... [l, h]]
def max_intersect( interval_list : list):
    if not interval_list :
        raise Exception("input list is empty or None")

    event_list = []

    for l, h in interval_list :
        event_list.append((l, 1))
        event_list.append((h, -1))

    event_list.sort()

    max_counter = 0
    curr_counter = 0
    res_point = event_list[0][0]
    for point, ev in event_list :
        curr_counter += ev
        
        if max_counter < curr_counter :
            max_counter = curr_counter
            res_point = point
    return res_point


def find_max_overlap(interval_list):
    if not interval_list:
        return None

    event_list = []
    
    # Create events: (coordinate, type)
    # Use +1 for start and -1 for end
    # Note: If [1, 5] and [5, 10] overlap at 5, we process starts before ends at the same coordinate.
    for low, high in interval_list:
        event_list.append((low, 1))
        event_list.append((high, -1))

    # Sort events by coordinate. 
    # If coordinates are equal, 'starts' (1) come before 'ends' (-1) 
    # to correctly count the boundary point.
    # print(f"event list before sort: {event_list}")
    event_list.sort(key=lambda x: (x[0], -x[1]))
    # print(f"event list after sort: {event_list}")

    max_overlap = 0
    current_overlap = 0
    best_point = event_list[0][0]

    for point, change in event_list:
        current_overlap += change
        
        if current_overlap > max_overlap:
            max_overlap = current_overlap
            best_point = point

    return best_point

# Example usage:
# intervals = [[1, 5], [10, 15], [5, 12], [6, 20]]
# print(f"The point with maximum overlap is: {find_max_overlap(intervals)}")


def main() :
    test_lists = [
        [[1, 5], [10, 15], [5, 12], [6, 20]] ,
        [ (-50, -45), (0 , 7) , (9, 20), (-30, 1), (5, 15), (3, 20), (100, 200), (110, 120) ],

    ]


    # for t in test_lists :
    #     print(f'input list of intervals: {t}')
    #     print(f"The point with maximum overlap is: {find_max_overlap(t)}")

    print('------------- 2nd fn ------------')
    for t in test_lists :
        print(f'input list of intervals: {t}')
        print(f"The point with maximum overlap is: {max_intersect(t)}")

if __name__ == '__main__' :
    main()
