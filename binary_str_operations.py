'''
    Binary string operations
    Examples :
        binary addition
            10 + 01 = 11
            10 + 11 = 101
            1011 + 1000 = 10011
            0010 + 0001 = 11

        binary division/mult/subtraction

'''

def bin_add (a: str , b :str, c:str = "0") :
    """
    Binary add two single binary characters : '1' or '0'
    return the result along with any carry digit
    """
    carry = 0
    ret = 0
    if len(a) > 1 or len(b) > 1 :
        raise Exception("Inputs should be binary strings of length 1 each")
    sum = int(a) + int(b) + int(c)
    if sum == 3 :
        ret = 1
        carry = 1
    elif sum == 2 :
        ret = 0
        carry = 1
    else :
        ret = int(a) + int(b) + int(c)
        carry = 0
    return str(ret), str(carry)


def binary_add(a :str, b:str) -> str :
    if a == "" or b == "" :
        raise Exception("One or more expected binary strings is missing or empty") 
    rev_a = a[::-1]
    rev_b = b[::-1]
    len_a = len(rev_a)
    len_b = len(rev_b)
    res = ""
    res_len = max(len_a, len_b)
    
    # Strings are reversed so we're starrtng from the least digit
    i = 0
    carry = 0
    while i < res_len :
        x = rev_a[i] if i < len_a else '0'
        y = rev_b[i] if i < len_b else '0'
        add, carry = bin_add(x, y, carry)
        res = res + add
        i = i + 1
    if carry != '0':
        res = res + carry
    #print(f"iters -> {i}, result -> {res[::-1]}")
    return str(int(res[::-1]))


# for i in range(len_a) :
#     if a[i] not in {'0', '1'} :
#         raise Exception("inputs should be binary strings")

# for i in range(len_b) :
#     if b[i] not in {'0', '1'} :
#         raise Exception("inputs should be binary strings")

# b , c = bin_add('1', '0')
# print(b , "carry:", c)

# b , c = bin_add('0', '0')
# print(b , "carry:", c)

# b , c = bin_add('0', '1')
# print(b , "carry:", c)

# b , c = bin_add('1', '1')
# print(b , "carry:", c)

print("----" * 5)
test_binstr = [
    ("0", "0"),
    ("1", "0"),
    ("0", "1"),
    ("1", "1"),
    ("10", "01"),
    ("101", "10111"),
    ("1001", "1000"),
    ("10101010", "010101"),
    ("11111111", "1111111"),
    ("11111111", "000011111111"),
]

for t in test_binstr :
    print(t[0] , t[1], binary_add(t[0], t[1]))

