class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if a == "" and b != "" :
            return b
        elif b == "" and a != "" :
            return a
        ret = ''
        carry = '0'
        alen = len(a)
        blen = len(b)
        aidx = alen - 1
        bidx = blen - 1
        while (True) :
            if aidx >= 0 and bidx >= 0 :
                tmp, c = self.add_binstr(a[aidx], b[bidx], carry)
                ret = ret + tmp
                carry = c
                aidx -= 1
                bidx -= 1
            elif aidx >= 0 and bidx < 0 :
                tmp, c = self.add_binstr(a[aidx], '0', carry)
                ret = ret + tmp
                carry = c
                aidx -= 1
            elif aidx < 0 and bidx >= 0 :
                tmp, c = self.add_binstr('0', b[bidx], carry)
                ret = ret + tmp
                carry = c
                bidx -= 1
            else : # aidx == 0 and bidx == 0
                if c == '1' :
                    ret = ret + c
                break
        return (ret)[::-1]

    def add_binstr(self, achar :str , bchar :str, c :str) -> (str, str) :
        if achar + bchar + c == '000' :
            retstr = '0'
            c = '0' 
        elif achar + bchar + c == '001' :
            retstr = '1'
            c = '0' 
        elif achar + bchar + c == '010' :
            retstr = '1'
            c = '0' 
        elif achar + bchar + c == '110' :
            retstr = '0'
            c = '1' 
        elif achar + bchar + c == '111' :
            retstr = '1'
            c = '1'
        elif achar + bchar + c == '101' :
            retstr = '0'
            c = '1'
        elif achar + bchar + c == '011' :
            retstr = '0' 
            c = '1'
        elif achar + bchar + c == '100' :
            retstr = '1' 
            c = '0' 
        return retstr, c


s = Solution()

test_str = [
    [ '1', '1', '10'],
    [ '10', '11', '101'],
    [ '101100', '11', '101111'],
    [ '100001', '111', '101000'],

]

for t in test_str :
    print(f'result: {s.addBinary(t[0], t[1])}')