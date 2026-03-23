# Leetcode #76. Minimum Window Substring
#
# Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that 
# every character in t (including duplicates) is included in the window. 
# If there is no such substring, return the empty string "".
#
# The testcases will be generated such that the answer is unique.
#
#
# Example 1:
#     Input: s = "ADOBECODEBANC", t = "ABC"
#     Output: "BANC"
#     Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
#
# Example 2:
#     Input: s = "a", t = "a"
#     Output: "a"
#     Explanation: The entire string s is the minimum window.
#
# Example 3:
#     Input: s = "a", t = "aa"
#     Output: ""
#     Explanation: Both 'a's from t must be included in the window.
#     Since the largest window of s only has one 'a', return empty string.
#
# Constraints:
#     m == s.length
#     n == t.length
#     1 <= m, n <= 105
#     s and t consist of uppercase and lowercase English letters.

class Solution:

    def sublst_in_lst(self, a : list, b: list) -> bool :
        '''
            b is expected to be smaller than a
            both a and b are expected to be sorted lists of alphabets
        '''
        alen = len(a)
        blen = len(b)
        if blen > alen :
            return False
        ia , ib = 0, 0
        ctr = 0
        while ib < blen :
            if b[ib] == a[ia] :
                ctr += 1
                ib += 1
                ia += 1
            else :
                ia += 1
            if ia >= alen :
                break
        return ctr == blen

    def minWindow(self, s: str, t: str) -> str:
        slen = len(s)
        tlen = len(t)
        if tlen > slen :
            return ""
        elif tlen == slen == 1 :
            return s if t == s else ""
        tlst = sorted(t)
        wndo = tlen
        for w in range(wndo, slen + 1) :
            for i in range(slen) :
                subs = sorted(s[i:i+w])
                if self.sublst_in_lst(subs, tlst) :
                    return s[i:i+w]
        return ""

test_strs = [
    ["ADOBECODEBANC", "ABC"] ,
    ["ABCXYZFFAST", "XYA"] ,
    ["trustintheprocesswontyou", "prcss"] ,
    ["a", "a"] ,
    ["a", "aa"] ,
    ["aa", "aa"] ,
    ["aaa", "aa"] ,
    ["ab", "A"] ,
]

# "AAAXYBCD"
#  "AA  B"

s = Solution()
for t in test_strs :
    print(f"min substr : {s.minWindow(t[0], t[1])}")