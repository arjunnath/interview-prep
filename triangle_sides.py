"""
    Triangle inequalities (there are several)
"""

def is_triangle(a: int, b:int, c:int) -> bool :
    # Sides can't be negative ints or 0
    if a < 1 or b < 1 or c < 1 :
        return False
    return (a < b + c) and (b < a + c) and (c < b + a)

def is_triangle_alt(a: int, b:int, c:int) -> bool :
    # Sides can't be negative ints or 0
    if a < 1 or b < 1 or c < 1 :
        return False
    return ( b > a - c) and (a > b - c) and ( b > c - a)

def is_triangle_opt(a: int, b:int, c:int) -> bool :
    # Sides can't be negative ints or 0
    if a < 1 or b < 1 or c < 1 :
        return False
    longest = max(a,b,c)
    sum = a + b + c
    return longest < (sum - longest)

test_triplets = [
    (3, 4, 5),
    (0, 9, 8),

]

print(f'is this a triangle : {is_triangle(3,4,5)}')

print(f'is this a triangle : {is_triangle_alt(5,3,4)}')
print(f'is this a triangle : {is_triangle_alt(23,41,5)}')

print(f'is this a triangle : {is_triangle_alt(20,20,2)}')

print(f'is this a triangle : {is_triangle_opt(23,41,5)}')
