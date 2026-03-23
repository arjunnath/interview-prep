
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
    ( '[[{{()(())}[]}[]{(})]]', "False"),
    ( '{[]}', "True") ,
    ( '{()}', "True") ,
    ( '{[()]}', "True") ,
    ( '{}()', "True") ,
    ( '{}[]()', "True") ,
    ( '{}[]()))', "False") ,
    [ '({[]})' , "True" ]
]

def check_parens_counter(s):
    if s is None or s == "" :
        return False
    s_len = len(s)
    if len(s) < 2 :
        return False
    c_ctr = 0 # curly
    b_ctr = 0 # brackets (round)
    s_ctr = 0 # square
 
    for i in range(0 , s_len) :
        if s[i] == '(' : 
            b_ctr += 1
        elif s[i] == '{' : 
            c_ctr += 1
        elif s[i] == '[' : 
            s_ctr += 1
        else :
            if i > 0:
                if s[i] == ')' and s[i-1] not in ['{', '['] :
                    b_ctr -= 1
                elif s[i] == '}' and s[i-1] not in ['(', '['] :
                    c_ctr -= 1
                elif s[i] == ']' and s[i-1] not in ['{', '('] :
                    s_ctr -= 1
                else :
                    return False
        if b_ctr < 0 or c_ctr < 0 or s_ctr < 0 :
            return False
    if (b_ctr + c_ctr + s_ctr) != 0 :
        return False
    return True

for s in paren_str_list :
    print(s[0], ", Expected:", s[1], ', Actual:', check_parens_counter(s[0]))

