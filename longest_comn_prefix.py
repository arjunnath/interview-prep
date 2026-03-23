# LeetCode #14. Longest Common Prefix

# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "". 
# Example 1:
#     Input: strs = ["flower","flow","flight"]
#     Output: "fl"
# Example 2:
#     Input: strs = ["dog","racecar","car"]
#     Output: ""
#     Explanation: There is no common prefix among the input strings.


class Solution:
    def longestCommonPrefix(self, strs: list) -> str:
        if not strs :
            return ""
        minlen = min( [ len(s) for s in strs])
        charset = set()
        retlist = []
        for i in range(minlen) :
            for s in strs :
                if s == "" :
                    return ""
                charset.add(s[i])
            if len(charset) == 1 :
                retlist.append(s[i])
            else :
                break
            charset = set()
        return "".join(retlist)

    def longestCommonPrefix_pointers(self, strs: list) -> str:
        if not strs :
            return ""
        fstrlen = len(strs[0])
        retidx = 0
        for idx in range(fstrlen) :
            ctr = 0
            char = strs[0][idx]
            for s in range(1 , len(strs)) :
                char2 = strs[s][idx:idx + 1] # use slices to avoid index exceptions
                if char2 == "" : # idx has crossed the end of one of the strings
                    return strs[0][0:retidx]
                elif char2 == char :
                    ctr += 1
                else :
                    return strs[0][0:retidx]
            if ctr == len(strs) - 1: # -1 because we dont count the first word in strs
                retidx += 1
        return strs[0][0:retidx]


test_strlists = [
    ["flower", "flow", "flight", "flex"],
    ["dog", "racecar", "car"],
    ["cir","car"],
    ["submarine","subpar", "subset", "sublet", "subsequent", "subaltern"],
    ['superman', 'supermax', 'supremacist', 'supper', 'supple', 'supercalifragilisticexpialidocious']
]
s = Solution()

# for t in test_strlists :
#     print(f'Input list = {t}, output = {s.longestCommonPrefix(t)}')

for t in test_strlists :
    print(f'Input list = {t}, output = {s.longestCommonPrefix_pointers(t)}')