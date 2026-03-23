#
# Check if a string sentence is a palindrome
# Here "sentence" means there can be whitespace and puntuation marks that should be ignored
# and solution should be case insensitive

test_strs = [
    ("", "False"),
    ("a", "True"),
    ("a a", "True"),
    ("               ", "False"),
    ("Too hot to hoot.", "True"),
    ("12 34 54321", "False"),
    ("12 34 54321a7", "True"),
    ("aaaab;aaaa'aa", "False"),
    ("xyx", "True"),
    ("xyyx", "True"),
    ("xxyx", "False"),
    ("xyx yx yxy xyxy  xyxyx", "True"),
    ("x yxyxyxyZyxyxy xy x", "True"),
    ("xyx;abcXY cba xyx", "False"),
    ("aAA.bBB.cCC; CCc:BBb:AAa ", "True"),
    ("aAA.bBB.cCC  XY; CCc:BBb:AAa ", "False")
]

def check_palindrome_sentence(s :str) -> bool :
    # First we remove all the unwanted characters and make lowercase    
    s_clean = ''.join([i.lower() for i in s if i.isalpha()])
    if s_clean is None or s_clean == "":
        return False
    slen = len(s_clean)
    for i in range(slen-1) :
        if i >= (slen-1-i) :
            break
        if s_clean[i] != s_clean[slen-1-i] :
            return False
    return True


def check_palindrome_sentence_inplace(s :str) -> bool :
    if s is None or s == "":
        return False
    slen = len(s) 
    i = 0
    j = slen - 1

    # Scan string and return false if there are no alpha chars in string
    for i in range(slen) :
        if s[i].isalpha() :
            break
        if i == slen - 1 :
            return False

    for k in range(slen) :
        # Make sure the index pointers dont cross-over
        if i >= j :
            break
        while not s[i].lower().isalpha() and i < j :
            i = i + 1
        while not s[j].lower().isalpha() and j > i :
            j = j - 1
        
        #print("i :", i , ", j :", j)
        # Here both i, j should be pointing to alphabet chars
        if s[i].lower() != s[j].lower() :
            return False
        i = i + 1
        j = j - 1
    
    return True

# ----------------------------
print('-' * 20)

print("Simple check palindrome sentence:\n")

for pst in test_strs :
    print(pst[0] , ", expected: ",pst[1], "--> ", check_palindrome_sentence(pst[0]))

print('-' * 20)

print("In-place check palindrome sentence:\n")

for pst in test_strs :
    print(pst[0] , ", expected: ", pst[1], "--> ", check_palindrome_sentence_inplace(pst[0]))

