'''
    Code to identify/check anagrams.
'''

test_strs  = [
    ('smaller', 'mallers', "True") ,
    ('listen', 'silent', "True") ,
    ('triangle', 'integral', "True") ,
    ('nonuniversalist', 'involuntariness', "True") ,
    ('flamingoes', 'goesflamim', "False") ,
    ('eleven plus two and three.', 'twelve and three plus one.', "True")
]

def is_anagram(str_a : str, str_b: str) -> bool :
    
    if str_a == "" or str_b == "":
        return False
    
    if len(str_a) != len(str_b) :
        return False
    
    a_map = {}
    b_map = {}

    for char in str_a :
        if char in a_map :
            a_map[char] += 1
        else :
            a_map[char] = 1

    for char in str_b :
        if char in b_map :
            b_map[char] += 1
        else :
            b_map[char] = 1

    #print(a_map, b_map)
    if a_map.keys() != b_map.keys() :
        return False
    for k in a_map :
        if a_map[k] != b_map[k] :
            return False
    return True


for t in test_strs :
    print(f'String A: {t[0]} , String B: {t[1]}, Expected {t[2]}, Result: {is_anagram(t[0], t[1])}')