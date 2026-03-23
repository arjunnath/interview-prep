
# List of parentheses strings to test.
paren_str_list = [
    ( None, "False") ,
    ( '', "False") ,
    ( '(', "False"),
    ( '()', "True"),
    ( '(()', "False"),
    ( '((((()', "False"),
    ( '()))))', "False"),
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

def check_gen_parens(s) :
    ro_stk = []
    cu_stk = []
    sq_stk = []

    #simple checks for empty strings and invalid start/end
    if s is None or s == "" :
         return False
    # if len(s)%2 != 0 :
    #     return False
    if s[0] not in ['(', '[' , '{'] :
        # invalid start
        return False
    if s[-1] not in [')', ']' , '}'] :
        # invalid end
        return False
    for i in range(0, len(s)) :

        # Check for mismatched close parens
        if i > 0 :
            if s[i] == ')' and s[i-1] in ['{', '[']:
                return False
            if s[i] == '}' and s[i-1] in ['(', '[']:
                return False
            if s[i] == ']' and s[i-1] in ['{', '(']:
                return False

        if s[i] == '(' :
            ro_stk.append(s[i])
        elif s[i] == ')' :
            if len(ro_stk) < 1 :
                return False
            ro_stk.pop()
        
        elif s[i] == '{' :
            cu_stk.append(s[i])
        elif s[i] == '}' :
            if len(cu_stk) < 1 :
                return False
            cu_stk.pop()

        elif s[i] == '[' :
            sq_stk.append(s[i])
        elif s[i] == ']' :
            if len(sq_stk) < 1 :
                return False
            sq_stk.pop()
        else :
            #Not a parentheses character
            return False
    total_len = len(ro_stk) + len(cu_stk) + len(sq_stk)
    #print("Total len :", total_len)
    if total_len < 1 :
        return True
    return False

print("*"*20)
# for item in str_list :
#     print(item , "-->", check_gen_parens(item))

for s in paren_str_list :
    print(s[0], ", Expected:", s[1], ', Actual:', check_gen_parens(s[0]))

print("*"*20)
