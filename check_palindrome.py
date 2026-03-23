#
# Check if a string is a palindrome
# Simple version
# 

test_strs = [
            ("", "False"),
            ("a", "True"),
            ("aa", "True"),
            ("ab", "False"),
            ("aaabbbbaaa", "True"),
            ("aaaabyaaaa", "False"),
            ("123454321", "True"),
            ("aaaabaaaaaa", "False"),
            ("xyx", "True"),
            ("xyyx", "True"),
            ("xxyx", "False"),
            ("xyxyxyxyxyxyxyxyx", "True"),
            ("xyxyxyxyZyxyxyxyx", "True"),
            ('A man, a plan, a canal: Panama', "True"),
        ]

def check_palindrome(s :str) -> bool :
    if s is None or s == "" :
        return False    
    slen = len(s)
    for i in range(slen-1) :
        if i >= slen-1-i :
            break
        #print("comparing: ", s[i], ",", s[slen-1-i])
        if s[i] != s[slen-1-i] :
            return False
    return True

# Leetcode #125 , Valid Palindrome
def isPalindrome(s: str) -> bool:
    # First remove non-relevant chars and empty spaces and conver to lowercase
    inputs = [c.lower() for c in s if c.isalnum()]
    #print(inputs)
    slen = len(inputs)
    if slen < 1 :
        return True
    # We only need to check the first half of the original string 
    # against the first half of the reverse
    for i in range(slen-1) :
        if i >= slen-1-i :
            break
        if inputs[i] != inputs[slen-1-i] :
            return False
    return True


for s in test_strs :
    print(s[0] , ", expected: ", s[1], "--> ", check_palindrome(s[0]))

print('------- alternate solution for Leetcode --------')

for s in test_strs :
    print(s[0] , ", expected: ", s[1], "--> ", isPalindrome(s[0]))
