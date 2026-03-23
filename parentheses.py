
test_lst = [
    None,
    "",
    '(',
    '()',
    '((((((',
    '((((()',
    '()))))',
    '((()))',
    '((((()())()x)',
    '((()))()()',
    '())()(())',
    '(()())()(())(',
    '((()())((())){()})'
]

def checkparens(s) :
    stk = []
    if s is None or s == "" :
        return False
    if s[0] != '(' or s[-1] != ')':
        # invalid parens start/end
        return False
    for i in range(0, len(s)) :
        if s[i] == '(' :
            stk.append(s[i])
        elif s[i] == ')' :
            if len(stk) < 1 :
                return False
            stk.pop()
        else :
            # Not a parentheses character
            return False
    if len(stk) == 0:
        return True
    return False

print("*"*20)

for s in test_lst :
    print( s , "-->", checkparens(s) )

print("*"*20)
