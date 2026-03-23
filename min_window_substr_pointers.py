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

from collections import Counter

class Solution:
    def __init__(self):
        self.window_freq_map = Counter()
        self.substr_map = Counter()
        self.mintuple = ()

    def update_min(self, t :tuple) -> None :
        '''
            Mintuple is a 3-tuple containing the size of the found substring along with indices 
            where it was found in the main string
            mintuple = (size, left_ptr, right_ptr)]
            eg: (5, 10, 15)
            Note : we could optimize futher by storing either of left ptr or right ptr since it can be calculated from size
        '''
        if len(self.mintuple) < 1 :
            self.mintuple = t
        else :
            if t < self.mintuple :
                self.mintuple = t
        #print(f'mintuple = {self.mintuple}')

    def remove_from_map(self, a :str) -> None :
        if a in self.window_freq_map :
            if self.window_freq_map[a] > 0 :
                self.window_freq_map[a] -= 1
            else:
                self.window_freq_map[a] = 0
        else :
            self.window_freq_map[a] = 0
        # print(f'remove from map op: {a, self.window_freq_map}')

    def add_to_map(self, a :str ) -> None :
        if a in self.window_freq_map :
            self.window_freq_map[a] += 1
        else :
            self.window_freq_map[a] = 1
        # print(f'add to map op: {a, self.window_freq_map}')

    # def reset_maps(self) -> None :
    #     self.window_freq_map = Counter()
    #     self.substr_map = Counter()

    def substr_in_str(self, a : str, b: str) -> bool :
        '''
            b is expected to be smaller than a
            both a and b are expected to be strings of alphabets
            using collections.Counter
        '''
        if len(self.window_freq_map) < 1 :
            self.window_freq_map = Counter(a)
            self.substr_map = Counter(b)
        # print(f'substr map, win freq map: {self.substr_map, self.window_freq_map}')
        # print(f'is substr: {self.substr_map <= self.window_freq_map}')
        # print(f'types: {type(self.substr_map), type(self.window_freq_map)}')
        return self.substr_map <= self.window_freq_map


    # def substr_in_str(self, a : str, b: str) -> bool :
    #     '''
    #         b is expected to be smaller than a
    #         both a and b are expected to be strings of alphabets
    #         We could use collections.Counter here but doing it the hard way
    #     '''
    #     adict = {}
    #     bdict = {}
    #     for c in a :
    #         if c not in adict :
    #             adict[c] = 1
    #         else :
    #             adict[c] += 1
    #     for c in b :
    #         if c not in bdict :
    #             bdict[c] = 1
    #         else :
    #             bdict[c] += 1
    #     for key in bdict :
    #         if adict.get(key) is None :
    #             return False
    #         if bdict.get(key) > adict.get(key) :
    #             return False
    #     return True


    def minWindow(self, s: str, t: str) -> str:
        slen = len(s)
        tlen = len(t)
        if tlen > slen or slen == 0 or tlen == 0:
            return ""
        elif tlen == slen == 1 :
            return s if t == s else ""
        lptr  = 0 # left side of moving window
        rptr = tlen # this is the right side of the moving window
        while( lptr <= (slen-tlen) ) :
            # isfound = self.substr_in_str(s[lptr:rptr], t)
            if self.substr_in_str(s[lptr:rptr], t) :
                # store only (size, left ptr, right ptr) in our min list
                self.update_min( (rptr-lptr, lptr, rptr) )
                lptr += 1
                self.remove_from_map( s[lptr-1] ) # udpate map
            else :
                if rptr < slen :
                    rptr += 1
                    self.add_to_map( s[rptr-1] ) # update map
                else :
                    break
        if len(self.mintuple) < 1 :
            return ""
        # Get the mintuple and unpack, 
        # Then use l, r to return the sliced of the main input string s
        size, l , r = self.mintuple
        return s[l:r]


test_strs = [
    ["ADOBECOD", "ABC"] ,
    ["ADOBECODEBANC", "ABC"] ,
    ["ABCXYZFFAST", "XYA"] ,
    ["trustintheprocesswontyou", "prcss"] ,
    ["a", "a"] ,
    ["a", "aa"] ,
    ["aa", "aa"] ,
    ["aaa", "aa"] ,
    ["ab", "A"] ,
    ["", ""] ,
    [ "kgfidhkthogxnvuxyezevfuaaiyufwjtezuxtwjxtqvmxhxlcijeqiytqrzfcpyzlvbvrksmcoybxxpbgyfwgepzvrezgcytabptnjgpxgtweiykgfiolxniqthzwfswihpvtxlseepkopwuueiidyquratphnnqxflqcyiiezssoomlsxtyxlsolngtctjzywrbvajbzeuqsiblhwlehfvtubmwuxyvvpwsrhutlojgwktegekpjfidgwzdvxyrpwjgfdzttizquswcwgshockuzlzulznavzgdegwyovqlpmnluhsikeflpghagvcbujeapcyfxosmcizzpthbzompvurbrwenflnwnmdncwbfebevwnzwclnzhgcycglhtbfjnjwrfxwlacixqhvuvivcoxdrfqazrgigrgywdwjgztfrbanwiiayhdrmuunlcxstdsrjoapntugwutuedvemyyzusogumanpueyigpybjeyfasjfpqsqotkgjqaxspnmvnxbfvcobcudxfl", "csdsrontugted"]
]

# "AAAXYBCD"
#  "AA  B"

for t in test_strs :
    s = Solution()
    print(f"min substr : {s.minWindow(t[0], t[1])}")

# print(f'window map: {s.window_freq_map}')
# print(f'substr map: {s.substr_map}')