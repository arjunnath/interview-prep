# Leetcode #139. Word Break
# Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.
# Note that the same word in the dictionary may be reused multiple times in the segmentation.
#
# Example 1:
#     Input: s = "leetcode", wordDict = ["leet","code"]
#     Output: true
#     Explanation: Return true because "leetcode" can be segmented as "leet code".
#
# Example 2:
#     Input: s = "applepenapple", wordDict = ["apple","pen"]
#     Output: true
#     Explanation: Return true because "applepenapple" can be segmented as "apple pen apple".
#     Note that you are allowed to reuse a dictionary word.
#
# Example 3:
#     Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
#     Output: false

class Solution:
    def wordBreak(self, s: str, wordDict: list) -> bool:
        if not str :
            return False
        if not wordDict :
            return False
        ctr = 0
        for i in range(len(wordDict)) :
            tmp_str = s
            for j in range(i, len(wordDict)) :
                sp = tmp_str.split(wordDict[j])
                if len(sp) > 1 and "" not in sp :
                    tmp_str = " ".join(sp)
                else :
                    tmp_str = "".join(sp)
            if tmp_str == "" :
                return True
        return False

test_pairs = [
    [ "catsandogcat" , ["cats","dog","sand","and","cat","an"] ]
]

s = Solution()

for t in test_pairs :
    print(f'input str : {t[0]}, word break list: {t[1]}, ouput : {s.wordBreak(t[0], t[1])}')
