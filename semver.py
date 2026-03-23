'''
    SemVer -> Semantic versions for sofware
'''

test_vers = [
    ('3.1.74', '1.7.90'),
    ('7.2.02', '7.2.020'),
    ('9.15.02', '9.15.2'),
    ('0.1.2', '0.2.1'),
    ('0.0.15', '0.0.14'),
    ('5.0.20', '5.0.2'),
    ('3.0.20', '2.1'),
    ('3.0.1', '3'),
    ('3', '4'),
]

def compare_versions(ver_a :str , ver_b :str) -> int :
    '''
    Compare 2 given semantic versions for software and 
    return if A is more recent than B.
    
    :param ver_a: Version string A
    :type ver_a: str
    :param ver_b: Version string B
    :type ver_b: str
    :return: Return 1 if A is more recent than B, 0 if they're the same, and -1 if B is more recent
    :rtype: integer -> 1, 0, -1
    '''

    if ver_a is None or ver_b is None or ver_a == "" or ver_b == "" :
        raise Exception("One or more expected string parameters is missing or None")
    
    a_lst = ver_a.split('.')
    b_lst = ver_b.split('.')
    a_lst = [int(i) for i in a_lst]
    b_lst = [int(i) for i in b_lst]

    # Normalise the version lengths by padding if necessary
    lendiff = len(a_lst) - len(b_lst)
    if lendiff < 0 :
        for i in range(lendiff) :
            a_lst.append(0)
    elif lendiff > 0 :
        for i in range(lendiff) :
            b_lst.append(0)
    #print(a_lst, b_lst)

    for i in range(len(a_lst)) :
        if a_lst[i] > b_lst[i] :
            return 1
        elif a_lst[i] == b_lst[i] :
            continue
        elif a_lst[i] < b_lst[i] :
            return -1
    return 0

# Testing
for t in test_vers :
    print(f'version {t} : {compare_versions(t[0], t[1])}')

