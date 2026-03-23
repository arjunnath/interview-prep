# from LeetCode.com
#
# Palindrome Number

# Given an integer x, return true if x is a palindrome, and false otherwise.

# Example 1:
# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.
#
# Example 2:
# Input: x = -121
# Output: false
# Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
#
# Example 3:
# Input: x = 10
# Output: false
# Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
#
# Constraints:
# -2^31 <= x <= 2^31-1
#
# Follow up: Could you solve it without converting the integer to a string?

def isPalindrome( x: int) -> bool:
    if x < 0 :
        return False
    tmpnum = 0
    tmp = x
    while tmp > 0 :
        tmpnum = (tmpnum * 10 ) + tmp%10
        tmp = tmp//10
    #print (tmpnum)
    return x == tmpnum

# If string conversions are allowed
# the code is a lot simpler
def isPalindrome_str( x : int) -> bool :
    return str(x) == str(x)[::-1]

test_ints = [
    -2,
    12345,
    123321,
    0,
    1,
    100,
    101,
    5554555,
    555445551,
]

for i in test_ints :
    print(i , isPalindrome(i))

print("------ with string conversion ------" )
for i in test_ints :
    print(i , isPalindrome_str(i))