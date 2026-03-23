
# List of parentheses strings to test.
paren_str_list = [
    ( None, "False") ,
    ( '', "False") ,
    ( '(', "False"),
    ( '()', "True"),
    ( '(()', "False"),
    ( '((((((()', "False"),
    ( '()))))))', "False"),
    ( '(((()))()())', "True"), 
    ( '()))()(())))', "False"), 
    ( '(())(((((())))))))', "False"),
    ( '((()())((())))', "True"),
    
    ( '{', "False"),
    ( '{}', "True"),
    ( '{{}', "False"),
    ( '{{{{{}', "False"),
    ( '{}}}}}', "False"),
    ( '{{}{{}}}}}', "False"),

    ( '[', "False"),
    ( '[]', "True"),
    ( '[[]', "False"),
    ( '[]]]', "False"),
    ( '[[[[[]', "False"),
    ( '[]]]]]', "False"),
    ( '[]]]]]]]', "False"),
    ( '[[[][]]]', "True"),

    ( '[{()]]]]]]', "False"),
    ( '[{{()(())}[]}[]{}()]', "True"),
    ( '[[{{()(())}[]}[]{(})]]', "False")
]

def check_parens_simple(s):
    close_map = {
                ')':'(',
                ']':'[',
                '}':'{'
            }
    stk = []

    if s is None or s == "":
        return False
    # if len(s)%2 != 0 :
    #     return False
    if s[0] not in close_map.values():
        return False
    if s[-1] not in close_map:
        return False
    
    for i in range(0, len(s)) :
        if s[i] not in close_map :
            stk.append(s[i])
        else :
            # check for an empty stack
            if len(stk) < 1 :
                return False
            p = stk.pop()
            # check mismatch close paren
            if close_map[s[i]] != p :
                return False
    if len(stk) < 1 :
        return True
    return False

for s in paren_str_list :
    print(s[0], ", Expected:", s[1], ', Actual:', check_parens_simple(s[0]))

