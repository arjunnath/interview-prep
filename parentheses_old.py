
str1 = '((()))()()'
str2 = ')()(())'
str3 = None
str4 = ""
str5 = '(()())()(())('

p_stack = []

def iterstring(s):
    if s is None or s == "":
        print('boo')
        return
    for i in range(0,len(s)) :
        print(s[i])

def pushstack(p_stack, c):
    p_stack.append(c)

def popstack(p_stack) :
    return p_stack.pop()

def makestack(s):
    t_stack = []
    if s is None or s == "":
        #print('boo')
        return []
    for i in range(0,len(s)) :
        t_stack.append(s[i])
    return t_stack

#iterstring(str1)
# print()
# iterstring(str2)
# print()
# iterstring(str3)
# print()
# iterstring(str4)

st = makestack(str1)
print(st)

st = makestack(str2)
print(st)

st = makestack(str3)
print(st)

st = makestack(str4)
print(st)

st = makestack(str1)
for i in range(0, len(st)) :
    print(st.pop())

st = []

# str1 = str2
# for i in range(0, len(str1)) :
#     if str1[i] == '(' :
#         st.append(str1[i])
#     elif str1[i] == ')' :
#         st.pop()
#     else :
#         raise Exception("Not a parenteses character")

# if len(st) == 0 :
#     print("good parens")
# else :
#     print("bad parens")

def checkparens(s) :
    stk = []
    if s is None or s == "" :
        #print("Empty string")
        return False
    if s[0] != '(' :
        #print("invalid parens start")
        return False
    for i in range(0, len(s)) :
        if s[i] == '(' :
            stk.append(s[i])
        elif s[i] == ')' :
            stk.pop()
        else :
            raise Exception("Not a parenteses character")
    if len(stk) == 0:
        return True
    else :
        return False

print("*"*20)
print(str1, "-->", checkparens(str1) )

print(str2, "-->",  checkparens(str2) )

print(str3, "-->",  checkparens(str3) )

print(str4, "-->",  checkparens(str4) )

print(str5, "-->",  checkparens(str5) )
print("*"*20)
